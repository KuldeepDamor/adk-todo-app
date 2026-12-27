# FastAPI Todo Application

A simple, robust Todo application built with **FastAPI**, **SQLite** (`sqlite3`), and a plain JavaScript frontend.

## Features

- **RESTful API**: Create, list, retrieve, update, delete, and toggle todos.
- **SQLite Storage**: Persistent storage using standard SQLite database (`todos.db`, or customizable via `DB_PATH` environment variable).
- **Web UI**: Interactive frontend served directly from FastAPI at the root (`/`), featuring task creation, completion toggling with strikethrough styling, and deletion.
- **Robust Testing**: Comprehensive test suite using `pytest`, `TestClient`, and isolated temporary databases per test.

---

## API Endpoints

- `GET /` - Serves the HTML frontend.
- `GET /todos/` - List all todos.
- `POST /todos/` - Create a new todo (`title`, `description`, `completed`).
- `GET /todos/{id}` - Get a specific todo by ID (returns `404` if missing).
- `PUT /todos/{id}` - Update a todo (`title`, `description`, `completed`).
- `DELETE /todos/{id}` - Delete a todo (returns `204` on success, `404` if missing).
- `PATCH /todos/{id}/toggle` - Flip a todo's completed status (returns `404` if missing).

---

## Setup & Installation

1. **Clone the repository and navigate into the project directory**.
2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## Running the App

Start the FastAPI application using Uvicorn:
```bash
uvicorn app:app --reload --port 8001
```
Open your browser and navigate to `http://127.0.0.1:8001`.

---

## Running Tests

Run the test suite using `pytest`:
```bash
pytest -v
```
