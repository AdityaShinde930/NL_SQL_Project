# Natural Language to SQL Project

## Overview

This project converts natural language queries into SQL queries using a locally running Large Language Model (Phi3 Mini via Ollama) and executes them on an SQLite database.

The user can interact with the database using normal English sentences instead of writing SQL queries manually.

---

## Technologies Used

- Python
- SQLite
- Ollama
- Phi3 Mini
- Git & GitHub

---

## Database

Table: `students`

Attributes:

- student_id (Primary Key)
- roll_no (Unique)
- name
- age
- course
- city

---

## Constraints Used

- PRIMARY KEY
- NOT NULL
- UNIQUE
- CHECK

---

## Features

- Natural Language to SQL conversion
- Local LLM execution
- CRUD Operations
- Database constraints
- SQLite database execution
- Automatic SQL generation

---

## Project Workflow

User Query
↓
Phi3 Mini (Ollama)
↓
SQL Query Generation
↓
SQLite Execution
↓
Result Display

---

## Example Queries

```text
Show all students from Pune

Show student with roll number 105

Show names of students from Mumbai

Add a student named Rahul with roll number 150

Delete student Rahul

Update Rahul age to 25
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/AdityaShinde930/NL_SQL_Project.git
```

### Install Ollama

Install Ollama from:

https://ollama.com

### Pull Model

```bash
ollama pull phi3:mini
```

### Install Python Package

```bash
pip install ollama
```

### Run Project

```bash
python app.py
```

---

## Author

Aditya Shinde