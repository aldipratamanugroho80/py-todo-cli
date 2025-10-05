# Simple TODO CLI (stores tasks in tasks.json)
# Usage:
#   python py_todo_cli.py add "Buy milk"
#   python py_todo_cli.py list
#   python py_todo_cli.py done 2
#   python py_todo_cli.py clear
import json, os, sys

DB = "tasks.json"

def load():
    if os.path.exists(DB):
        with open(DB, encoding="utf-8") as f: return json.load(f)
    return []

def save(tasks):
    with open(DB, "w", encoding="utf-8") as f: json.dump(tasks, f, indent=2, ensure_ascii=False)

def main():
    if len(sys.argv) < 2:
        print(__doc__); return
    cmd = sys.argv[1]
    tasks = load()
    if cmd == "add":
        text = " ".join(sys.argv[2:]).strip()
        if not text: print("Task text required"); return
        tasks.append({"text": text, "done": False})
        save(tasks); print("Added.")
    elif cmd == "list":
        if not tasks: print("(no tasks)"); return
        for i,t in enumerate(tasks, 1):
            mark = "✔" if t.get("done") else "•"
            print(f"{i:2}. {mark} {t['text']}")
    elif cmd == "done":
        idx = int(sys.argv[2]) if len(sys.argv)>2 else 0
        if idx<1 or idx>len(tasks): print("Invalid index"); return
        tasks[idx-1]["done"] = True; save(tasks); print("Marked done.")
    elif cmd == "clear":
        save([]); print("Cleared all tasks.")
    else:
        print("Unknown command")

if __name__ == "__main__":
    main()
