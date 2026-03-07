# LinkForge

A full-stack URL shortening service built with FastAPI, Redis, and React.
Screenshots

<img width="1776" height="887" alt="{90E53806-54F4-40BA-8F4C-8A2B79166EFA}" src="https://github.com/user-attachments/assets/35af8e96-02e5-44ff-ae8d-2c54ad1f707f" />

<img width="1425" height="891" alt="{B415E740-1861-4071-84C7-28F710493AEC}" src="https://github.com/user-attachments/assets/a306e523-1f16-4d63-8fe3-c0e4aed472b5" />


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
