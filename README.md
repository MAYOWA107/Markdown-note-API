# Markdown Notes API with Grammar Checking & Redis Caching

A Django REST Framework backend for creating and managing Markdown notes, rendering notes as HTML, checking grammar using the LanguageTool API, and optimizing repeated grammar requests with Redis caching.

---

# Features

- Create Markdown notes
- Update existing notes
- Delete notes
- List all notes
- Render Markdown notes as HTML
- Grammar checking using LanguageTool API
- Redis caching for faster repeated grammar checks
- RESTful API architecture
- Service layer separation for cleaner backend design

---

# Tech Stack

- Python
- Django
- Django REST Framework
- Redis
- Markdown
- Requests
- LanguageTool API

---

# Project Structure

```bash
notes_api/
│
├── notes_app/
│   ├── models.py
│   ├── views.py
│   ├── service.py
│   ├── serializers.py
│   ├── urls.py
│
├── core/
│   ├── settings.py
│   ├── urls.py
│
└── manage.py
```

---

# API Endpoints

## Create Note

```http
POST /create_note/
```

### Request Body

```json
{
  "title": "My Note",
  "content": "# Hello World"
}
```

---

## List Notes

```http
GET /notes
```

---

## Update Note

```http
PUT /update_note/<id>/
```

---

## Delete Note

```http
DELETE /delete_note/<id>
```

---

## Render Markdown as HTML

```http
GET /note/<id>/render
```

### Example Response

```json
{
  "title": "My Note",
  "content": "<h1>Hello World</h1>"
}
```

---

## Grammar Checker

```http
GET /note/<id>/checker/
```

### Example Response

```json
[
  [
    "The singular demonstrative pronoun ‘this’ does not agree with the plural verb ‘are’.",
    [
      {
        "value": "These"
      }
    ]
  ]
]
```

---

# Redis Caching

Grammar check results are cached using Redis to reduce repeated external API calls and improve performance.

## Cache Strategy

- Cache key generated using note content
- Cached responses expire automatically after a set timeout
- Prevents unnecessary requests to LanguageTool API

---

# External APIs Used

## LanguageTool API

Official Website:

https://languagetool.org/

API Endpoint:

https://api.languagetool.org/v2/check

---

# Installation

## Clone Repository

```bash
git clone https://github.com/MAYOWA107/Markdown-note-API.git
cd markdown-note-API

---

## Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux / Mac

```bash
source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Redis Locally

Make sure Redis server is running locally.

Default Redis URL:

```bash
redis://127.0.0.1:6379
```

---

## Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## Start Development Server

```bash
python manage.py runserver
```

---

# Learning Goals Behind This Project

This project was built to practice:

- External API integration
- Service layer architecture
- Redis caching
- Markdown processing
- API response transformation
- REST API design
- Backend optimization strategies

---


Built with Django and Django REST Framework as a backend engineering practice project.