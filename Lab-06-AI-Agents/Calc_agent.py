import fnmatch
import os
import platform
import subprocess
import time
from datetime import datetime

import pyautogui
import pygetwindow as gw

from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.2:3b", temperature=0)

OUTPUT_DIR = "agent_files"   # files created by the agent are saved here


# ---------------- Tool 1: Calculator (from before) ----------------
@tool
def calculator(expression: str) -> str:
    """Opens the Windows Calculator and calculates a maths expression.
    Use this for any arithmetic. Example input: '25*4' or '(10+5)/3'."""
    expression = expression.replace("×", "*").replace("x", "*").replace("÷", "/").replace(" ", "")
    allowed = "0123456789+-*/()."
    if not all(ch in allowed for ch in expression):
        return "Invalid expression. Only numbers and + - * / ( ) are allowed."
    try:
        result = eval(expression, {"__builtins__": {}})
    except Exception as e:
        return f"Could not calculate: {e}"

    subprocess.Popen("calc.exe")
    time.sleep(2)
    windows = gw.getWindowsWithTitle("Calculator")
    if windows:
        try:
            windows[0].activate()
        except Exception:
            pass
        time.sleep(0.5)
    pyautogui.press("esc")
    pyautogui.write(expression, interval=0.15)
    pyautogui.press("enter")
    return f"The result of {expression} is {result}"


# ---------------- Tool 2: Date and Time ----------------
@tool
def get_date_time() -> str:
    """Gets the current date and time. Use when the user asks what day,
    date or time it is."""
    now = datetime.now()
    return now.strftime("Today is %A, %d %B %Y. The time is %I:%M %p.")


# ---------------- Tool 3: Notepad ----------------
@tool
def write_in_notepad(text: str) -> str:
    """Opens Windows Notepad and types the given text into it.
    Use when the user wants something written in Notepad."""
    subprocess.Popen("notepad.exe")
    time.sleep(2)
    windows = gw.getWindowsWithTitle("Notepad")
    if windows:
        try:
            windows[0].activate()
        except Exception:
            pass
        time.sleep(0.5)
    pyautogui.write(text, interval=0.03)
    return f"Opened Notepad and typed: {text}"


# ---------------- Tool 4: File Search ----------------
@tool
def search_files(pattern: str, directory: str = ".") -> str:
    """Searches for files by name or extension inside a directory (including
    sub-folders). 'pattern' can be a name like 'report' or an extension like
    '.pdf'. 'directory' is the folder to search, for example 'C:\\MSC AI'.
    Defaults to the current folder."""
    directory = os.path.expanduser(directory)
    if not os.path.isdir(directory):
        return f"Directory not found: {directory}"

    if "*" not in pattern:
        pattern = f"*{pattern}" if pattern.startswith(".") else f"*{pattern}*"
    pattern = pattern.lower()

    matches = []
    for root, _dirs, files in os.walk(directory):
        for name in files:
            if fnmatch.fnmatch(name.lower(), pattern):
                matches.append(os.path.join(root, name))
                if len(matches) >= 20:
                    break
        if len(matches) >= 20:
            break

    if not matches:
        return f"No files matching '{pattern}' found in {directory}."
    return f"Found {len(matches)} file(s) (max 20 shown):\n" + "\n".join(matches)


# ---------------- Tool 5: File Creation ----------------
@tool
def create_text_file(filename: str, content: str) -> str:
    """Creates a text file with the given content. 'filename' is the name,
    for example 'notes.txt'. The file is saved in the 'agent_files' folder."""
    filename = os.path.basename(filename)          # block paths like ..\\..\\x
    if not filename.lower().endswith(".txt"):
        filename += ".txt"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.abspath(os.path.join(OUTPUT_DIR, filename))
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return f"File created at {path}"


# ---------------- Tool 6: System Information ----------------
@tool
def get_system_info() -> str:
    """Gets operating system, processor and memory information about this
    computer. Use when the user asks about their system, PC, CPU, RAM or OS."""
    info = [
        f"OS: {platform.system()} {platform.release()} (version {platform.version()})",
        f"Processor: {platform.processor()}",
        f"CPU cores (logical): {os.cpu_count()}",
    ]
    try:
        import psutil
        mem = psutil.virtual_memory()
        info.append(f"Memory: {mem.total / 1024**3:.1f} GB total, "
                    f"{mem.available / 1024**3:.1f} GB available")
    except ImportError:
        info.append("Memory: install psutil (pip install psutil) to see memory info")
    return "\n".join(info)


# ---------------- Register tools ----------------
tools = [calculator, get_date_time, write_in_notepad,
         search_files, create_text_file, get_system_info]
tools_by_name = {t.name: t for t in tools}
llm_with_tools = llm.bind_tools(tools)

SYSTEM_PROMPT = (
    "You are a helpful assistant with tools. Use the right tool for each request: "
    "calculator for maths, get_date_time for date or time, write_in_notepad to write "
    "text in Notepad, search_files to find files, create_text_file to save a text "
    "file, get_system_info for computer information. "
    "Only call a tool when the user asks for it. After you get the tool result, "
    "give the user a short final answer."
)


def run_agent(user_input):
    messages = [SystemMessage(content=SYSTEM_PROMPT), HumanMessage(content=user_input)]

    for _ in range(5):
        response = llm_with_tools.invoke(messages)
        messages.append(response)

        if not response.tool_calls:
            return response.content

        for call in response.tool_calls:
            print(f"  [Using tool: {call['name']} with {call['args']}]")
            selected_tool = tools_by_name.get(call["name"])
            if selected_tool is None:
                result = f"Unknown tool: {call['name']}"
            else:
                try:
                    result = selected_tool.invoke(call["args"])
                except Exception as e:
                    result = f"Tool error: {e}"
            messages.append(ToolMessage(content=str(result), tool_call_id=call["id"]))

    return "Stopped: too many steps."


if __name__ == "__main__":
    print("Multi-tool Agent ready! Type 'exit' to quit.\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        if user_input == "":
            continue
        print("Agent:", run_agent(user_input), "\n")