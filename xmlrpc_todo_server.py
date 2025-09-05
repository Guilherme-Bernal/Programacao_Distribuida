# xmlrpc_todo_server.py
from xmlrpc.server import SimpleXMLRPCServer, Fault
from datetime import datetime
import threading

HOST = 'localhost'
PORT = 50007
MAX_DESC_LEN = 500

_tasks = []
_next_id = 1
_lock = threading.Lock()

def _now_iso():
    return datetime.now().isoformat(timespec='seconds')

def create_task(title, description):
    """
    Cria uma tarefa com {id, title, created_at, finished_at, description}.
    Limita description a 500 caracteres.
    """
    if not isinstance(title, str) or not title.strip():
        raise Fault(400, "title must be a non-empty string")
    if not isinstance(description, str):
        raise Fault(400, "description must be a string")
    if len(description) > MAX_DESC_LEN:
        description = description[:MAX_DESC_LEN]

    global _next_id
    with _lock:
        task = {
            "id": _next_id,
            "title": title.strip(),
            "created_at": _now_iso(),
            "finished_at": None,  # None = tarefa aberta (usar allow_none=True no client)
            "description": description,
        }
        _tasks.append(task)
        _next_id += 1
        return task

def finish_task(task_id):
    """Finaliza tarefa por id. Retorna a tarefa atualizada."""
    if not isinstance(task_id, int):
        raise Fault(400, "task_id must be int")
    with _lock:
        for t in _tasks:
            if t["id"] == task_id:
                if t["finished_at"] is None:
                    t["finished_at"] = _now_iso()
                return t
    raise Fault(404, f"task id {task_id} not found")

def list_tasks(mode="all"):
    """Lista tarefas: mode in {'all','open','finished'} (case-insensitive)."""
    if not isinstance(mode, str):
        raise Fault(400, "mode must be string")
    m = mode.lower()
    if m not in {"all", "open", "finished"}:
        raise Fault(400, "mode must be one of: all, open, finished")
    with _lock:
        if m == "all":
            data = list(_tasks)
        elif m == "open":
            data = [t for t in _tasks if t["finished_at"] is None]
        else:
            data = [t for t in _tasks if t["finished_at"] is not None]
    return data

def ping():
    return {"status": "ok", "time": _now_iso()}

if __name__ == "__main__":
    server = SimpleXMLRPCServer((HOST, PORT), allow_none=True, logRequests=True)
    server.register_introspection_functions()
    server.register_function(create_task)
    server.register_function(finish_task)
    server.register_function(list_tasks)
    server.register_function(ping)
    print(f"XML-RPC TODO server on http://{HOST}:{PORT} (methods: create_task, finish_task, list_tasks, ping)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer shutting down...")
