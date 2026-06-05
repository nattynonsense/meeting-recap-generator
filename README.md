# Meeting Recap Generator Microservice

# Overview
The Meeting Recap Generator is a Big Pool microservice in the Virtual Book Club application.  
Its purpose is to take meeting notes and generate a short, readable summary.  
The service exposes a simple POST endpoint that accepts meeting notes and returns a recap in JSON format.

This microservice runs independently and communicates with the main program through HTTP requets, never through direct imports or function calls.

---

# Features
- Accepts meeting notes and a meeting ID
- Generates a short summary (first 150 characters)
- Returns structured JSON
- Includes FastAPI auto-generated documentation at `/docs`
- Runs as a standalone microservice on its own port

---

# Technologies Used
- Python 3.x  
- FastAPI  
- Uvicorn  

---

# Project Structure