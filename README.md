# Programming Skills Assessment Platform

A web-based programming assessment application built using **Python Flask**. It allows users to create accounts, select a programming language, attempt multiple-choice questions, and view their assessment results.

## Features

- User Registration and Login
- Secure Password Hashing
- User Dashboard
- Five Programming Languages:
  - Python
  - C++
  - Java
  - JavaScript
  - C#
- 100 MCQs for each programming language
- One question displayed at a time
- Instant answer feedback
- Correct answer display for incorrect responses
- Automatic score calculation
- Assessment result with percentage
- 70% passing criteria
- Responsive user interface

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- HTML5
- CSS3
- JavaScript
- Jinja2

## Project Structure

```text
Programming_Skills_Assessment/
│
├── app/
│   ├── static/
│   │   └── css/
│   ├── templates/
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   └── seed_questions.py
│
├── instance/
├── run.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Anoosha128/Programming_Skills_Assessment.git
```

### 2. Open the Project Folder

```bash
cd Programming_Skills_Assessment
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
venv\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python run.py
```

### 7. Open in Browser

```text
http://127.0.0.1:5000/
```

## Assessment Information

| Feature | Details |
|---|---|
| Programming Languages | 5 |
| Total MCQs | 500 |
| Questions per Language | 100 |
| Passing Percentage | 70% |
| Framework | Flask |
| Database | SQLite |

## Developer

**Developed by: Anoosha Aman**

This project was developed as a programming skills assessment platform to provide an interactive way to practice and evaluate programming knowledge.

---

*Programming Skills Assessment Platform — Learn, Practice, and Evaluate.*

