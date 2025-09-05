# xmlrpc_todo_client.py
import xmlrpc.client

HOST = 'localhost'
PORT = 50007

def show(title, tasks):
    print(f"\n== {title} ==")
    if not tasks:
        print("(vazio)")
        return
    for t in tasks:
        print(f"- id={t['id']} | title={t['title']} | created_at={t['created_at']} | finished_at={t['finished_at']}")
        if t['description']:
            print(f"  desc: {t['description']}")

if __name__ == "__main__":
    proxy = xmlrpc.client.ServerProxy(f"http://{HOST}:{PORT}/", allow_none=True)

    # Criar pelo menos 3 tarefas
    t1 = proxy.create_task("Comprar mantimentos", "Leite, ovos, pão, frutas")
    t2 = proxy.create_task("Estudar redes", "Revisar sockets TCP/UDP e HTTP")
    t3 = proxy.create_task("Exercício", "Caminhada de 30 minutos no parque")

    # Listar todas
    show("Todas (depois de criar 3)", proxy.list_tasks("all"))

    # Finalizar uma (por exemplo, t2)
    done = proxy.finish_task(t2["id"])
    print(f"\nFinalizada: id={done['id']} title={done['title']} finished_at={done['finished_at']}")

    # Listar finalizadas
    show("Finalizadas", proxy.list_tasks("finished"))

    # Listar abertas
    show("Abertas", proxy.list_tasks("open"))
