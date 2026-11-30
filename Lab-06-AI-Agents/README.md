# Lab 06: Building Tool-Using AI Agents with Ollama

**Module:** PUSL 3205 Large Language Models and Generative AI
**Status:** Completed (Parts A to D)

## Objective
Build AI agents that use a local LLM to decide which tool to call to complete a user's request. Starting from a single calculator tool, the agent is extended with more tools, persistent memory, retrieval from a university knowledge base (RAG) and Google Calendar.

## Summary

| Part | Agent | Tools | File |
|---|---|---|---|
| A | Calculator agent | Calculator (opens Windows Calculator) | `Calc_agent.py` |
| A (exercise) | Multi-tool agent | Calculator, date and time, Notepad, file search, file creation, system information | `Calc_agent.py` |
| B | Memory agent | Calculator, save memory (SQLite) | `memory_agent.py` |
| C | RAG-powered agent | Calculator, memory search, university knowledge search (RAG) | `rag_agent.py` (+ `rag_core.py`) |
| D | Calendar agent | Everything in Part C, plus create calendar event and get today's schedule | `calendar_agent.py`, `calendar_tools.py` |

| Item | Value |
|---|---|
| LLM | Llama 3.2 3B via Ollama (temperature 0) |
| Framework | LangChain (`ChatOllama`, `@tool`, `bind_tools`) |
| Memory | SQLite (`agent_memory.db`) |
| Knowledge base | ChromaDB built in Lab 05 from the NSBM *Computing Awards Handbook* |
| Calendar | Google Calendar API with OAuth 2.0, time zone Asia/Colombo |
| Platform | Windows 11 (Part A controls Calculator and Notepad) |

**Result:** every tool was called correctly in testing: 6 of 6 in Part A, and all memory, RAG, calculator and calendar requests in Parts B to D. Two tool-choice mistakes in Part B and a duplicate calendar event are discussed under Observations.

## Folder Structure
```
Lab-06-AI-Agents/
├── README.md
├── requirements.txt
├── Calc_agent.py        # Part A and exercise
├── memory_agent.py      # Part B
├── rag_core.py          # RAG functions from Lab 05 (used by Part C)
├── ingest.py            # builds the ChromaDB used by Part C
├── rag_agent.py         # Part C
├── calendar_tools.py    # Part D: Google Calendar tools
├── calendar_agent.py    # Part D
├── data/
│   └── COMPUTING AWARD HANDBOOK_MOHE (2).pdf
└── screenshots/         # Figure A1 to Figure D4
```
Not stored in the repository: `credentials.json` and `token.json` (Google login secrets), `agent_memory.db`, `chroma_db/`, `agent_files/` and the virtual environment.

## How the Agent Works
Every agent uses the same loop:

```
user message
     │
     v
LLM with tools bound ──> no tool needed? ──> final answer
     │
     │ tool call (name + arguments)
     v
run the Python tool ──> tool result added to the conversation ──> back to the LLM
```

1. The system prompt and the user's message are sent to the LLM, which knows each tool's name, description and arguments through `bind_tools`.
2. If the LLM decides a tool is needed, it returns a **tool call** instead of text.
3. The program runs that Python function and sends the result back as a `ToolMessage`.
4. The LLM reads the result and either calls another tool or writes the final answer.
5. The loop stops after 5 steps to prevent endless tool calls.

The **docstring** of each tool matters: it is what the LLM reads to decide when to use the tool.

## Setup
Uses the same environment as Lab 05.
```powershell
py -3.12 -m venv rag_env
.\rag_env\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
```
Part C also needs the knowledge base: run `python ingest.py` once in this folder.

**Google Calendar (Part D only):**
1. In Google Cloud Console, create a project and enable the **Google Calendar API**.
2. Configure the OAuth consent screen and add your Google account as a **test user**.
3. Create an **OAuth client ID** of type **Desktop app**, download the JSON, and save it in this folder as `credentials.json`.
4. The first run prints a sign-in link (or opens a browser) and saves `token.json` after you allow access.

## Part A: Calculator Agent and Multiple Tools
```powershell
python Calc_agent.py
```
The calculator tool checks the expression contains only numbers and `+ - * / ( ) .`, calculates it, then opens Windows Calculator and types it in with `pyautogui`. The exercise adds five more tools.

| # | Query | Tool chosen | Result |
|---|---|---|---|
| A1 | 45+89 | `calculator` (`'45+89'`) | 134, and Windows Calculator opened showing 45 + 89 = 134 |
| A2 | What is the date today? | `get_date_time` | "Tuesday, December 1, 2026" |
| A3 | Open Notepad and write Hello Students | `write_in_notepad` (`'Hello Students'`) | Notepad opened with "Hello Students" typed in |
| A4 | Find all PDF files in C:\MSC AI | `search_files` (`'.pdf'`, `'C:\\MSC AI'`) | Found the handbook and Lab sheet 5 |
| A5 | Create a file called test.txt with Hello World | `create_text_file` (`'test.txt'`, `'Hello World'`) | `agent_files\test.txt` created |
| A6 | Show my computer specifications | `get_system_info` | Windows 11, 16 logical processors, 15.7 GB RAM (2.0 GB available) |

![A1 calculator](screenshots/Figure%20A1.png)

![A2 date](screenshots/Figure%20A2.png)

![A3 Notepad](screenshots/Figure%20A3.png)

![A4 file search](screenshots/Figure%20A4.png)

![A5 file creation](screenshots/Figure%20A5.png)

![A6 system information](screenshots/Figure%20A6.png)

**Safety choices**
- The calculator only accepts numbers and arithmetic symbols, and runs `eval` with no built-in functions, so the LLM cannot run arbitrary code.
- The file creation tool removes any folder path from the file name and always saves into `agent_files/`, so the agent cannot write anywhere else on the computer. The lab sheet asks for the file in a specific folder, but it is saved to `agent_files/` by design.
- File search returns at most 20 results.

## Part B: Memory with SQLite
```powershell
python memory_agent.py
```
Commands: `/memory` shows saved facts, `/clear` wipes memory, `exit` quits.

The agent has two kinds of memory, both stored in SQLite:
- **Short-term:** a `messages` table keeps the conversation, and the last 20 messages are sent to the LLM each turn.
- **Long-term:** a `facts` table stores important facts saved with the `save_memory` tool. All saved facts are added to the system prompt at the start of every turn.

Because both tables are stored in a file, the agent still remembers after the program is closed and restarted.

| # | Input | Tool | Result |
|---|---|---|---|
| B1 | `/clear` | | Memory cleared |
| B2 | My name is Kamaya | `save_memory` | Saved; replied "Hello Kamaya!" |
| B3 | I am studying BSc Data Science at NSBM | `save_memory` | Saved |
| B4 | What is 15 * 8? | `calculator` | 120 |
| B5 | `exit`, restart, then "whats my name" | `save_memory` (wrong tool) | **"Your name is Kamaya"**, remembered after restarting |
| B6 | What am I studying? | `save_memory` (wrong tool) | "You're studying BSc Data Science at NSBM" |
| B7 | `/memory` | | 3 facts, including the name saved twice |

![B1 clear](screenshots/Figure%20B1.png)

![B2 save name](screenshots/Figure%20B2.png)

![B3 save course](screenshots/Figure%20B3.png)

![B4 calculator](screenshots/Figure%20B4.png)

![B5 name after restart](screenshots/Figure%20B5.png)

![B6 course after restart](screenshots/Figure%20B6.png)

![B7 saved facts](screenshots/Figure%20B7.png)

**What this shows:** the answers in B5 and B6 were correct because the facts were loaded from SQLite into the system prompt, which proves the memory survives a restart. However, the model called `save_memory` again on two questions instead of just answering. This saved the name a second time: the first copy had been stored as `The user\u2019s name is Kamaya` (the apostrophe written as an escape code), so the database's `UNIQUE` rule did not recognise the second, normal copy as a duplicate.

## Part C: RAG-Powered Agent
```powershell
python ingest.py      # once
python rag_agent.py
```
This agent reuses the Lab 05 RAG system as a tool. The LLM writes a search query, `search_university_knowledge` retrieves the matching handbook chunks from ChromaDB with their file and page, and the LLM answers from them. It also has `calculator` and `search_memory`, and shares the same SQLite memory as Part B.

| # | Query | Tool and arguments | Result |
|---|---|---|---|
| C1 | Does the internship count towards the GPA? | `search_university_knowledge` (`'Internship count towards GPA NSBM'`) | Correct: it does not count towards the GPA but counts towards the credit requirement at Level 3 |
| C2 | Which degrees does the Faculty of Computing offer? | `search_university_knowledge` (`'Faculty of Computing degrees'`) | Correct: all five degrees, approved by the UGC and Ministry of Higher Education |
| C3 | What is 120 / 4? | `calculator` (`'(120/4)'`) | 30 |
| C4 | What is my name? | `search_memory` (`'name'`) | "Your name is Kamaya", remembered from Part B |
| C5 | What is the canteen menu? | `search_university_knowledge` (`'canteen menu'`) | Said it could not find it in the sources and suggested asking the administration or student union |

![C1 internship](screenshots/Figure%20C1.png)

![C2 degrees](screenshots/Figure%20C2.png)

![C3 calculator](screenshots/Figure%20C3.png)

![C4 memory](screenshots/Figure%20C4.png)

![C5 canteen](screenshots/Figure%20C5.png)

Unlike Part B, the RAG agent used the dedicated `search_memory` tool for the memory question, and chose the correct tool for all five queries.

## Part D: Google Calendar Tools
```powershell
python calendar_agent.py
```
`calendar_agent.py` adds two tools to the Part C agent without rewriting it:
- `create_calendar_event(title, date, start_time, duration_minutes, description)`
- `get_todays_schedule()`

Today's date is added to the system prompt, so the LLM can convert phrases like "tomorrow at 3pm" into the `YYYY-MM-DD` and 24-hour `HH:MM` formats the tool expects. Events use the `Asia/Colombo` time zone.

| # | Query | Tool and arguments | Result |
|---|---|---|---|
| D1 | Add an event called LLM Lab Review tomorrow at 3pm for 1 hour | `create_calendar_event` (`2026-12-02`, `15:00`, 60 min) | Created; shown in Google Calendar on Wednesday 2 December, 3:00 to 4:00 pm |
| D2 | Add an event called Study Session today at 9pm | `create_calendar_event` (`2026-12-01`, `21:00`, 60 min) | Created; shown in Google Calendar on Tuesday 1 December, 9:00 to 10:00 pm |
| D3 | What is my schedule today? | `get_todays_schedule` | "Study Session, 21:00 to 22:00" |
| D4 | Does the internship count towards the GPA? | `search_university_knowledge` (`'Internship GPA'`) | Correct, from page 11, showing the RAG tool still works alongside the calendar tools |

![D1 create event](screenshots/Figure%20D1.png)

![D2 create event today](screenshots/Figure%20D2.png)

![D3 today's schedule](screenshots/Figure%20D3.png)

![D4 RAG in calendar agent](screenshots/Figure%20D4.png)

The agent correctly turned "tomorrow" into 2026-12-02, "3pm" into 15:00 and "today" into 2026-12-01, and the default duration of 60 minutes was applied when none was given.

**Problems solved in Part D**
- **Expired token:** the first attempt failed with `invalid_grant: Token has been expired or revoked`. Google expires refresh tokens after 7 days for apps in *Testing* mode. Deleting `token.json` and signing in again fixed it.
- **Access blocked (Error 403):** Google only lets approved test users sign in to an app that has not been verified, so my account had to be added as a test user on the OAuth consent screen.
- **Two-step verification:** Google Cloud Console now requires two-step verification on the account before the project settings can be opened.
- **Agent inventing the cause:** when the token had expired, the agent told me to "contact the university administration", which was not the real problem. An agent can invent explanations for tool errors, so error messages should be clear and shown to the user.

## Observations
- **Tool choice was mostly reliable:** with clear docstrings, the 3B model picked the right tool for every request in Parts A, C and D, and filled in the arguments correctly, including file patterns, folder paths and calendar dates.
- **The model rewrites queries for RAG:** for the same internship question, the agent searched for "Internship count towards GPA NSBM" in Part C (top result: page 3, the Dean's message) and "Internship GPA" in Part D (top result: page 11, the correct page). Both answers were right, but the shorter query retrieved better evidence, which shows that the LLM's wording affects what RAG finds.
- **Wrong tool calls in Part B:** the memory agent called `save_memory` when it was asked a question, which created a duplicate fact. The Part C agent, which has a separate `search_memory` tool, handled the same question correctly. Giving the model a tool for each action makes its choices clearer.
- **Data quality in memory:** one fact was saved with the apostrophe as an escape code (`\u2019`), so the same information was stored twice. Normalising text before saving it would prevent this.
- **Duplicate calendar events:** the "LLM Lab Review" event was created twice because I stopped the program with Ctrl+C and repeated the request. The tool does not check for an existing event, so a real assistant should check the calendar and ask for confirmation before creating one.
- **Final replies can be weak:** after writing in Notepad, the agent's final reply was just "Hello Students" rather than a confirmation, and in A6 it said "16 CPU cores" although the tool reports 16 *logical* processors (the CPU has 10 physical cores). The tool results were correct, but the small model summarised them loosely.
- **Tools cover what the LLM cannot do:** the model cannot do reliable arithmetic, know today's date, see files, remember past sessions, read the handbook or change a calendar on its own. Each tool covers one of these gaps.
- **Security matters with real accounts:** the calendar tools act on a real Google account, so OAuth scopes, test users and keeping `credentials.json` and `token.json` private are important.

## Limitations
- Part A only works on Windows, and the mouse and keyboard must not be touched while the agent types into Calculator or Notepad.
- The calendar agent creates events without asking for confirmation and does not check for duplicates.
- The memory does not remove duplicate or near-duplicate facts.
- The agent stops after 5 steps, so long multi-step requests can be cut short.
- RAG answers inherit the Lab 05 limitations with tables in the handbook.

## Conclusion
I built a series of tool-using agents with LangChain and a local Llama 3.2 3B model, starting with a calculator and adding desktop tools, persistent SQLite memory, RAG over the university handbook and Google Calendar. All six Part A tools worked, the agent remembered my name and course after a restart, answered handbook questions correctly with RAG, and created real Google Calendar events from natural-language requests such as "tomorrow at 3pm". The tests also showed the limits of a small model: occasional wrong tool calls, loose summaries of tool results, and actions such as creating events that need confirmation and duplicate checks before they could be trusted in a real assistant.