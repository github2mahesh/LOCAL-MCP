# Local MCP Project

This is a simple project demonstrating how to use **MCP (Model Context Protocol)** with multiple servers.

## 📌 Features

* Math server (local)
* Weather server (HTTP)
* LangChain agent to use tools automatically

---

## 📁 Files

* `client.py` → main program
* `mathserver.py` → math tools (add, multiply)
* `weatherserver.py` → weather tool

---

## ⚙️ Setup

### 1. Install dependencies

```bash
uv sync
```

### 2. Create `.env` file

```
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Run

### Start weather server

```bash
python weatherserver.py
```

### Run client

```bash
python client.py
```

---

## ✅ Output

```
96
The current weather in New York City is sunny.
```

---

## ⚠️ Note

* Start the weather server before running the client

