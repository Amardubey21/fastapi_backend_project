# FastAPI Task Manager API

A Task Management REST API built with FastAPI, SQLite, SQLAlchemy, and Pydantic.

## Overview

This project demonstrates backend development concepts such as:

* REST APIs
* CRUD Operations
* Database Integration
* User Registration
* Password Hashing
* API Testing
* API Documentation

## Features

* Create Tasks
* Read Tasks
* Update Tasks
* Delete Tasks
* User Registration
* Password Hashing with Bcrypt
* Interactive Swagger Documentation
* API Testing with PyTest
* SQLite Database Storage

## Technologies Used

* Python
* FastAPI
* SQLAlchemy
* SQLite
* Pydantic
* Passlib
* Bcrypt
* PyTest
* Streamlit

## Project Structure

```text
Task Manager Api/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── crud.py
├── auth.py
├── frontend.py
├── test_main.py
├── requirements.txt
└── task_manager.db
```

## Installation

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Backend Server

```bash
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

## Run Frontend

```bash
streamlit run frontend.py
```

## Run Tests

```bash
pytest
```

## API Endpoints

### Home

```http
GET /
```

### Get All Tasks

```http
GET /tasks/
```

### Create Task

```http
POST /tasks/
```

### Update Task

```http
PUT /tasks/{task_id}
```

### Delete Task

```http
DELETE /tasks/{task_id}
```

### Register User

```http
POST /register/
```

## Sample Request

```json
{
  "username": "demo_user",
  "email": "demo@example.com",
  "password": "123456"
}
```

## Skills Demonstrated

* Backend Development
* API Design
* Database Management
* Authentication Basics
* Software Testing
* Version Control
* Documentation

## Future Improvements

* JWT Authentication
* User Login
* Task Ownership
* Search & Filtering
* Docker Deployment
* Cloud Deployment
