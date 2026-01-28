Backend Developer Intern Assignment

Project Overview
This project is developed as part of a Backend Developer Intern assignment.
It demonstrates secure authentication, protected APIs, and CRUD operations using FastAPI and PostgreSQL.
The goal is to build a simple, scalable, and real-world backend system.

Tech Stack
FastAPI
PostgreSQL
SQLAlchemy ORM
JWT Authentication
bcrypt Password Hashing
Swagger (OpenAPI)

Features
User registration and login
Secure password hashing
JWT-based authentication
Protected API routes
Role-based architecture (user/admin ready)
Task CRUD APIs
Automatic Swagger API documentation

Project Structure
backend
main.py
models.py
schemas.py
database.py
auth.py
requirements.txt

How to Run the Backend

Install dependencies
pip install -r requirements.txt

Start the FastAPI server
uvicorn main:app --reload

Backend will run at
http://127.0.0.1:8000

API Documentation
Swagger UI is available at
http://127.0.0.1:8000/docs

Swagger can be used to
Register users
Login and get JWT token
Test protected APIs
Perform task CRUD operations

Frontend
A simple frontend is included to test the APIs.
Frontend is served using Python HTTP Server to avoid browser CORS issues.

Run frontend
python -m http.server

Authentication Flow
User registers with username and password
Password is hashed using bcrypt
User logs in and receives a JWT token
JWT token is required for protected routes
Token is validated on every request

Error Handling
Duplicate usernames are prevented
Clear error messages are returned
Proper HTTP status codes are used

Example error response
Username already exists

Notes
Database enforces unique usernames
Project is easily scalable
Ready for future enhancements like admin roles, caching, or Docker

