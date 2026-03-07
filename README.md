# LinkForge

A full-stack URL shortening service built with FastAPI, Redis, and React.

Features
- URL shortening with Base62 encoding
- Redis caching for fast redirects
- Rate limiting to prevent abuse
- Link expiration support
- Click analytics
- React frontend with link history

Tech Stack
Backend: FastAPI, SQLAlchemy, Redis  
Frontend: React  
Database: SQLite

Run Backend
cd backend
uvicorn app.main:app --reload

Run Frontend
cd frontend
npm start
