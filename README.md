# 📊 Industrial Data Fetcher

A **production-ready** Python data fetcher implementing FAANG-level engineering practices.

## ✨ What It Does

Fetches data from REST APIs with enterprise-grade error handling, logging, and structured output. Built for scalability and reliability.

## 🏗️ Architecture & Patterns

- **Proper Logging** – Dual handlers (file + console) with structured formatting, never `print()`
- **Type Hints** – Full type annotations for code clarity and IDE support
- **Error Handling** – Granular exception catching (Timeout, ConnectionError, HTTPError, JSONDecodeError)
- **Session Management** – Connection pooling via `requests.Session` for performance
- **Context Managers** – Automatic resource cleanup with `with` statements
- **Cross-Platform Support** – `pathlib` for robust file handling
- **CLI Arguments** – `argparse` for real-world tool design
- **Timestamped Outputs** – Automatic file versioning without collisions

## 🚀 Features

- Fetch from any REST API endpoint
- Automatic data persistence to JSON
- Configurable record limits for testing
- Comprehensive logging to `logs/app.log`
- Built-in timeout handling (10s)

## 📝 Usage

```bash
python data_fetcher.py --endpoint posts --limit 10
python data_fetcher.py --endpoint todos
python data_fetcher.py --endpoint users --limit 5
```

## 📦 Dependencies

- `requests` – HTTP library with session management
- Python 3.7+

## 📤 Sample Output

The fetcher saves timestamped JSON files in the `data/` directory:

```json
[
  {
    "userId": 1,
    "id": 1,
    "title": "delectus aut autem",
    "completed": false
  },
  {
    "userId": 1,
    "id": 2,
    "title": "quis ut et aut quia",
    "completed": false
  }
]
```

**File naming convention:** `YYYYMMDD_HH_MM_YYYY_{endpoint}.json`

## 🎯 Industry Practices Demonstrated

✅ Senior-level code patterns  
✅ Production-ready error handling  
✅ Structured logging conventions  
✅ Type safety with annotations  
✅ Resource management best practices  
✅ CLI tool development

## 📋 Project Structure

```
.gitignore          # Ignores data/, logs/, venv
data/               # Generated JSON outputs (gitignored)
logs/               # Application logs (gitignored)
venv_practice/      # Virtual environment (gitignored)
data_fetcher.py     # Main script
README.md           # This file
LICENSE             # MIT License
```

## 📄 License

This project is licensed under the **MIT License** – see [LICENSE](LICENSE) for details.

---

_Study-ready code designed for Python engineers leveling up to production standards._
