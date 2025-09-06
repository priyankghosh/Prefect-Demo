

# 🛠️ Prefect 3.x Local Workflow (Free Setup)

### 0. **Pre-Requisites**

```bash
# In powershell set local policy to run scripts for py-venv
Get-Execution Policy
Set-Execution Policy -Scope Process -ExecutionPolicy Bypass
Get-Execution Policy

python -m venv prefect-venv
./prefect-enc/Scripts/Activate.ps1
```

---

### 1. **Install Prefect**

```bash
pip install -U prefect
prefect version
```

---

### 2. **Write a Flow** (`hello.py`)

```python
from prefect import flow

@flow
def hello_flow():
    print("Hello Prefect from local setup!")

if __name__ == "__main__":
    hello_flow()
```

Test it:

```bash
python hello.py
```

---

### 3. **Start a Local Server (with UI)**

```bash
prefect server start
```
OR
```bash
prefect server start --background
```

* Server runs at: [http://127.0.0.1:4200](http://127.0.0.1:4200)
* Leave this running in one terminal (or use `--background` if you want it detached).

---

### 4. **Deploy Your Flow**

In another terminal (while the server is running):

```bash
prefect deploy hello.py:hello_flow -n demo-deployment
```

* Registers your flow deployment with the local server.
* You’ll see it listed under **Deployments** in the UI.

---

### 5. **Run the Deployment**

Manual trigger:

```bash
prefect deployment run 'hello-flow/demo-deployment'
```

* Creates a flow run immediately.
* You can monitor it in the **UI → Flow Runs** tab.

---

### 6. **(Optional) Schedule Runs**

Add a schedule during deploy:

```bash
prefect deploy hello.py:hello_flow -n scheduled-deployment --interval 60
```

(Runs every 60 seconds).

---

### 7. **Monitor in the UI**

* Open: [http://127.0.0.1:4200](http://127.0.0.1:4200)
* See deployments, flow runs, logs, and state history.

---

### 8. **Stop the Local Server**

* If you started in foreground → `Ctrl+C`
* If you used `--background` → kill the process manually (since `prefect server stop` doesn’t work cleanly on Windows):

```powershell
Get-Process | Where-Object { $_.Path -like "*prefect-env*python.exe" } | Stop-Process -Force
```

---

## 🚀 Summary Command Order

```bash
# 1. Start local server
prefect server start

# (new terminal)
# 2. Deploy
prefect deploy hello.py:hello_flow -n demo-deployment

# 3. Run
prefect deployment run 'hello-flow/demo-deployment'

# 4. Monitor
# open http://127.0.0.1:4200 in browser

# 5. Stop server (Ctrl+C if foreground)
```

---

👉 Do you want me to also prepare a **PowerShell script bundle** (`start_prefect.ps1` / `stop_prefect.ps1`) so you can manage your local Prefect server like a service on Windows?
