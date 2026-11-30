"""RAG-powered AI agent: Calculator + Memory Search + University Knowledge (RAG).
Needs rag_core.py and the chroma_db folder from Lab 5 (run ingest.py first)."""
import re
import sqlite3
from datetime import datetime

from langchain_core.messages import (AIMessage, HumanMessage, SystemMessage,
                                     ToolMessage)
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

from rag_core import LLM_MODEL, TOP_K, get_vectorstore   # <- the RAG from Lab 5

DB_FILE = "agent_memory.db"
HISTORY_LIMIT = 20

llm = ChatOllama(model=LLM_MODEL, temperature=0)
vectorstore = get_vectorstore()


# ====================== SQLite memory ======================
def get_conn():
    return sqlite3.connect(DB_FILE)


def init_db():
    with get_conn() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT, role TEXT NOT NULL,
            content TEXT NOT NULL, created_at TEXT NOT NULL)""")
        conn.execute("""CREATE TABLE IF NOT EXISTS facts (
            id INTEGER PRIMARY KEY AUTOINCREMENT, fact TEXT NOT NULL UNIQUE,
            created_at TEXT NOT NULL)""")


def now():
    return datetime.now().isoformat(timespec="seconds")


def save_message(role, content):
    with get_conn() as conn:
        conn.execute("INSERT INTO messages (role, content, created_at) VALUES (?,?,?)",
                     (role, content, now()))


def load_history(limit=HISTORY_LIMIT):
    with get_conn() as conn:
        rows = conn.execute("SELECT role, content FROM messages ORDER BY id DESC LIMIT ?",
                            (limit,)).fetchall()
    return [HumanMessage(content=c) if r == "user" else AIMessage(content=c)
            for r, c in reversed(rows)]


def load_facts():
    with get_conn() as conn:
        return [r[0] for r in conn.execute("SELECT fact FROM facts ORDER BY id")]


def save_fact(fact):
    try:
        with get_conn() as conn:
            conn.execute("INSERT INTO facts (fact, created_at) VALUES (?,?)", (fact, now()))
        return True
    except sqlite3.IntegrityError:
        return False          # already stored


def clear_memory():
    with get_conn() as conn:
        conn.execute("DELETE FROM messages")
        conn.execute("DELETE FROM facts")


# ====================== Automatic memory detection ======================
FIRST_PERSON = re.compile(r"\b(i|i'm|im|my|me|mine)\b", re.IGNORECASE)

EXTRACT_PROMPT = """Extract facts the USER states about THEMSELVES in the message below
(their name, course, interests, goals, preferences, background).
Rules:
- One short fact per line, written like: The user's name is Alex
- Ignore questions, general knowledge and requests.
- If there is nothing personal to remember, reply with exactly: NONE

Message: {message}"""


def detect_memories(user_input):
    """Ask the LLM if the message contains personal info worth remembering."""
    if not FIRST_PERSON.search(user_input):      # quick filter: skip, saves time
        return
    text = llm.invoke(EXTRACT_PROMPT.format(message=user_input)).content
    new_facts = []
    for line in text.splitlines():
        line = line.strip().lstrip("-*• ").strip()
        if not line or line.upper().startswith("NONE") or len(line) > 150:
            continue
        if save_fact(line):
            new_facts.append(line)
    if new_facts:
        print("\n[NEW MEMORIES DETECTED]")
        for f in new_facts:
            print(f"[SAVED] {f}")


# ====================== Tools ======================
@tool
def calculator(expression: str) -> str:
    """Calculates a maths expression. Use for any arithmetic.
    Example input: '25*4' or '(10+5)/3'."""
    expression = expression.replace("×", "*").replace("x", "*").replace("÷", "/").replace(" ", "")
    if not all(ch in "0123456789+-*/()." for ch in expression):
        return "Invalid expression. Only numbers and + - * / ( ) are allowed."
    try:
        return f"The result of {expression} is {eval(expression, {'__builtins__': {}})}"
    except Exception as e:
        return f"Could not calculate: {e}"


@tool
def search_memory(query: str) -> str:
    """Searches the stored information about the user (name, course, interests,
    preferences). Use when the user asks about themselves or something they
    told you earlier."""
    facts = load_facts()
    if not facts:
        return "No stored information about the user yet."
    words = [w for w in re.findall(r"\w+", query.lower()) if len(w) > 2]
    hits = [f for f in facts if any(w in f.lower() for w in words)]
    return "\n".join(hits or facts[-10:])        # no keyword match -> latest facts


@tool
def search_university_knowledge(query: str) -> str:
    """Searches the university knowledge base (handbooks and uploaded PDFs).
    Use for any question about programmes, modules, subjects, credits,
    rules, assessments or other university information."""
    print(f"\n[EXECUTING] Searching university knowledge for: '{query}'...")
    docs = vectorstore.similarity_search(query, k=TOP_K)
    if not docs:
        return "No relevant information found in the university documents."
    return "\n\n".join(
        f"Source: {d.metadata['source']}, Page: {d.metadata['page']}\n{d.page_content}"
        for d in docs
    )


tools = [calculator, search_memory, search_university_knowledge]
tools_by_name = {t.name: t for t in tools}
llm_with_tools = llm.bind_tools(tools)

SYSTEM_PROMPT = (
    "You are a helpful university assistant with three tools. "
    "Use search_university_knowledge for ANY question about the university, "
    "programmes, modules or subjects. Use search_memory when the user asks about "
    "themselves or something they told you before. Use calculator for maths. "
    "Answer ONLY from the tool results. If the tool results do not contain the "
    "answer, say you could not find it. Mention the source file and page when you "
    "use university documents."
)


# ====================== Agent loop ======================
def run_agent(user_input):
    detect_memories(user_input)                      # store new personal info

    messages = [SystemMessage(content=SYSTEM_PROMPT)]
    messages += load_history()
    messages.append(HumanMessage(content=user_input))

    answer = "Stopped: too many steps."
    for _ in range(5):
        response = llm_with_tools.invoke(messages)
        messages.append(response)

        if not response.tool_calls:
            answer = response.content
            break

        for call in response.tool_calls:
            print(f"\n[TOOL SELECTED] {call['name']}")
            print(f"[TOOL ARGUMENTS] {call['args']}")
            selected = tools_by_name.get(call["name"])
            try:
                result = selected.invoke(call["args"]) if selected else "Unknown tool"
            except Exception as e:
                result = f"Tool error: {e}"
            preview = str(result)[:300].replace("\n\n", "\n")
            print(f"[TOOL RESULT] {preview}{'...' if len(str(result)) > 300 else ''}")
            messages.append(ToolMessage(content=str(result), tool_call_id=call["id"]))

    save_message("user", user_input)
    save_message("assistant", answer)
    return answer


if __name__ == "__main__":
    init_db()
    print("RAG Agent ready! Commands: /memory, /clear, exit\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        if not user_input:
            continue
        if user_input == "/memory":
            print("Saved facts:", load_facts() or "none", "\n")
            continue
        if user_input == "/clear":
            clear_memory()
            print("Memory cleared.\n")
            continue
        print("\nAgent:", run_agent(user_input), "\n")