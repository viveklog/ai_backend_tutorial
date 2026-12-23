# DevTrack – Issue Tracking API

## Project Overview

DevTrack is a Django-based REST API for managing reporters and software development issues. It uses JSON files for data storage and demonstrates Object-Oriented Programming concepts such as abstraction, inheritance, and polymorphism.

## Features

- Create and retrieve reporters.
- Create and retrieve issues.
- Filter issues by ID and status.
- Validate reporter and issue data.
- Generate unique IDs automatically.
- Handle invalid requests with appropriate HTTP status codes.
- Use different issue descriptions based on priority.

## Technologies Used

- Python
- Django
- JSON
- Postman

## Project Setup

### 1. Clone the repository

```bash
git clone [YOUR_GITHUB_REPOSITORY_URL]
cd devtrack
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Django

```bash
pip install django
```

### 4. Run the development server

```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`.

## API Endpoints

### Reporters

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/reporters/` | Create a reporter |
| GET | `/api/reporters/` | Retrieve all reporters |
| GET | `/api/reporters/?id=1` | Retrieve a reporter by ID |

### Issues

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/issues/` | Create an issue |
| GET | `/api/issues/` | Retrieve all issues |
| GET | `/api/issues/?id=1` | Retrieve an issue by ID |
| GET | `/api/issues/?status=open` | Filter issues by status |

## Object-Oriented Design

The project uses an abstract `BaseEntity` class with `validate()` and `to_dict()` methods.

- `Reporter` inherits from `BaseEntity`.
- `Issue` inherits from `BaseEntity`.
- `CriticalIssue` and `LowPriorityIssue` inherit from `Issue`.

Polymorphism is demonstrated by overriding the `describe()` method in the two specialized issue classes.

## Design Decision

JSON files were chosen for data storage instead of Django's ORM database because the assignment requires JSON-based storage. Reusable helper functions handle reading and writing JSON data.

## Screenshots

Postman success and failure screenshots are included in the `screenshots/` directory.

## Data Storage

- `reporters.json` stores reporter records.
- `issues.json` stores issue records.



## API Testing

### Successful Issue Creation
![Issue Success](screenshots/issue-success.png)

### Issue Validation Error
![Issue Validation Error](screenshots/issue-validation-error.png)