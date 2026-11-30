"""Part D: the Part C RAG agent + Google Calendar tools.
Run:  python calendar_agent.py   (needs rag_agent.py, rag_core.py, calendar_tools.py)"""
import datetime as dt

import rag_agent as base                      # Part C agent (calculator, memory, RAG)
from calendar_tools import create_calendar_event, get_todays_schedule

# Add the two new tools to the existing agent
base.tools += [create_calendar_event, get_todays_schedule]
base.tools_by_name = {t.name: t for t in base.tools}
base.llm_with_tools = base.llm.bind_tools(base.tools)

today = dt.date.today()
base.SYSTEM_PROMPT += (
    f" Today is {today.strftime('%A')}, {today.isoformat()}. "
    "Use create_calendar_event to add events to the calendar (convert dates like "
    "'tomorrow' or 'next Monday' into YYYY-MM-DD and times into 24-hour HH:MM). "
    "Use get_todays_schedule when asked about today's schedule or plans."
)

if __name__ == "__main__":
    base.init_db()
    print("Calendar Agent ready! Commands: /memory, /clear, exit\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        if not user_input:
            continue
        if user_input == "/memory":
            print("Saved facts:", base.load_facts() or "none", "\n")
            continue
        if user_input == "/clear":
            base.clear_memory()
            print("Memory cleared.\n")
            continue
        print("\nAgent:", base.run_agent(user_input), "\n")
