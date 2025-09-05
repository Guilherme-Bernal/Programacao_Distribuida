# Programação Distribuída — Sockets, HTTP e XML-RPC

Repositório com exercícios práticos usando **sockets TCP**, **HTTP** (servidor básico) e **XML‑RPC** (RPC sobre HTTP) em Python.

## Pré‑requisitos
- Python 3.10+
- (Opcional) VS Code
- Windows PowerShell (ou terminal de sua preferência)

## Setup rápido
Crie e ative um ambiente virtual (recomendado):
- **Windows (PowerShell)**
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  python -m pip install --upgrade pip
  ```
- **macOS/Linux**
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  python -m pip install --upgrade pip
  ```

> Observação: os módulos `argparse`, `socket`, `http.server` e `xmlrpc` são da **biblioteca padrão** — não é necessário instalar nada.

## Estrutura
- `ipc_sockets.py` — TCP **cliente/servidor** simples (1 conexão por vez).
- `ipc_socketsmulti.py` — TCP servidor que aceita **várias conexões** (thread por cliente).
- `http_get_server.py` — servidor HTTP que responde `Hello, world!` em `/`.
- `xmlrpc_demo.py` — demo básica de **XML‑RPC** (funções `pow`, `add`, `mul`).
- `xmlrpc_todo_server.py` — servidor XML‑RPC para **lista de tarefas**.
- `xmlrpc_todo_client.py` — cliente XML‑RPC que valida a interface do servidor de tarefas.
- `README_IPC.md` — guia rápido específico dos exercícios de sockets.

Todas as aplicações usam, por padrão, a porta **`50007`** em `localhost`.

---

## 1) Sockets TCP

### `ipc_sockets.py` (eco simples)
Abra **dois terminais** na pasta do projeto.

- **Servidor**:
  ```powershell
  python ipc_sockets.py -s
  ```
- **Cliente**:
  ```powershell
  python ipc_sockets.py
  ```

**Resultado esperado**
- Servidor: `Connected by ('127.0.0.1', <porta>)`
- Cliente: `Received b'Hello, world'`

### `ipc_socketsmulti.py` (vários clientes)
- **Servidor**:
  ```powershell
  python ipc_socketsmulti.py -s
  ```
- **Clientes** (abra dois terminais):
  ```powershell
  python ipc_socketsmulti.py --name c1 --hold
  python ipc_socketsmulti.py --name c2 --hold
  ```
No servidor você verá `Active: 1`, `Active: 2`, etc. Para checar no Windows:
```powershell
Get-NetTCPConnection -LocalPort 50007 | Where-Object {$_.State -eq 'Established'} | Measure-Object
```

---

## 2) HTTP GET

### `http_get_server.py`
- Rodar:
  ```powershell
  python http_get_server.py
  ```
- Navegador: <http://localhost:50007/>
- Saída: **Hello, world!**

Se a porta estiver ocupada, troque a porta dentro do arquivo (ex.: `8000`) e acesse `http://localhost:8000/`.

---

## 3) XML‑RPC (demo)

### `xmlrpc_demo.py`
- **Servidor**:
  ```powershell
  python xmlrpc_demo.py -s
  ```
- **Cliente**:
  ```powershell
  python xmlrpc_demo.py
  ```

---

## 4) XML‑RPC — Lista de Tarefas

### Servidor: `xmlrpc_todo_server.py`
Campos da tarefa: **id, title, created_at, finished_at, description** (descrição limitada a **500** caracteres).  
Métodos:
- `create_task(title, description)`
- `finish_task(id)`
- `list_tasks(mode)` com `mode ∈ { "all", "open", "finished" }`

Rodar servidor:
```powershell
python xmlrpc_todo_server.py
```

### Cliente: `xmlrpc_todo_client.py`
Valida a interface fazendo:
1. Criar **3** tarefas
2. Listar **todas**
3. Finalizar **uma**
4. Listar **finalizadas**
5. Listar **abertas**

Rodar cliente:
```powershell
python xmlrpc_todo_client.py
```

**Observações**
- O servidor usa `allow_none=True` para enviar `finished_at=None` quando a tarefa está aberta.
- Armazenamento **em memória** (não persiste após reiniciar) — o enunciado não exige persistência.
- Para mudar a porta, altere `PORT` **no servidor e no cliente**.

---

## Solução de problemas

- **Porta em uso**  
  ```powershell
  netstat -ano -p TCP | findstr 50007
  # depois:
  Stop-Process -Id <PID> -Force
  ```
  Ou troque a porta nos arquivos.

- **`Ctrl+C` não encerra**  
  Use o ícone de lixeira do terminal no VS Code, ou:
  ```powershell
  Get-NetTCPConnection -LocalPort 50007 | Select-Object -ExpandProperty OwningProcess
  Stop-Process -Id <PID> -Force
  ```

- **Firewall no Windows**  
  Permita o acesso do Python quando o alerta aparecer.

---

## Entrega (ZIP)
Na pasta do repositório:
```powershell
Compress-Archive -Path .\xmlrpc_todo_server.py, .\xmlrpc_todo_client.py -DestinationPath xmlrpc_todo.zip -Force
```
No macOS/Linux:
```bash
zip -9 xmlrpc_todo.zip xmlrpc_todo_server.py xmlrpc_todo_client.py
```

---

## Licença
Uso educacional.
