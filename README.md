# Production AI Agent

## Features

- LangChain 1.x
- LangGraph
- OpenRouter
- Tool Calling
- Tavily Web Search
- Wikipedia
- Persistent SQLite Memory
- File Save Tool
- File Read Tool
- Logging
- Rich CLI

---

## Installation

```bash
git clone <repo>

cd AI-Agent
```

Create a virtual environment.

```bash
python -m venv .venv
```

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

Install packages.

```bash
pip install -r requirements.txt
```

Copy

```
.env.example
```

to

```
.env
```

Fill in

```
OPENROUTER_API_KEY

TAVILY_API_KEY
```

Run

```bash
python main.py
```

---

## Example

```
You > What is LangGraph?

Assistant >

LangGraph is...
```

---

## Tools

The model can automatically

- Search the web
- Search Wikipedia
- Save files
- Read files
- Delete files
- List files

No manual routing is required.

---

## Folder Structure

```
AI-Agent/
│
├── app/
├── data/
├── logs/
├── main.py
├── requirements.txt
└── README.md
```