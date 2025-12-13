# ElderCare (智慧养老)

This repository contains an initial skeleton for an ElderCare system (Spring Boot + Vue + self-hosted face recognition service). See the backend, frontend and face-service folders for details.

Run instructions (local dev):
- Backend: cd backend && ./mvnw spring-boot:run (requires Java 17, MySQL). Configure src/main/resources/application.yml.
- Frontend: cd frontend && npm install && npm run dev (requires Node 18+).
- Face service: cd face-service && pip install -r requirements.txt && python app.py (requires face_recognition library).

Database: MySQL - create database eldercare and set credentials in backend application.yml.

Sample images are in face-service/samples/ (replace with real face images).
