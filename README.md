#  URL Shortening Service API

A modern, high-performance URL shortener REST API built with **Python**, **FastAPI**, and **SQLite**. This service allows users to convert long web links into unique, 6-character shortened identifiers and automatically handles HTTP redirections while tracking usage analytics.

##  Features

- **Robust Database Persistence:** Uses SQLite to securely store original URLs, short codes, and access statistics.
- **Collision-Free Key Generation:** Built-in loop mechanism checking the database dynamically to ensure generated codes are unique.
- **Instant Web Redirection:** Leverages FastAPI's `RedirectResponse` to perform lightning-fast HTTP redirections.
- **Analytics Tracking:** Automatically increments and updates a click counter column in real-time each time a shortened link is accessed.
- **Interactive API Documentation:** Built-in interactive UI (Swagger) for real-time endpoint testing and schema validation.
- **Data Validation:** Implements strict data structure enforcement using Pydantic models.

##  Installation & Setup

1. **Clone/Download:** Save the project files (`main.py`, `database.py`, `keygen.py`) into your workspace directory.
2. **Install Dependencies:** Open your terminal in that folder and run:
   ```bash
   pip install fastapi uvicorn