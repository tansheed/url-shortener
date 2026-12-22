# URL Shortener

**Version 1.1**

A lightweight URL shortening service built with **Python, FastAPI, SQLAlchemy, SQLite, and Base62 encoding**.

Convert long URLs into compact identifiers, store them persistently, and retrieve the original URLs whenever needed.

---

## Features

- **URL Shortening:** Converts database IDs into compact Base62 identifiers.
- **Duplicate Detection:** Checks whether a URL already exists before creating a new database entry.
- **URL Retrieval:** Decodes short codes and retrieves their corresponding original URLs.
- **Persistent Storage:** Stores URL mappings in an SQLite database.
- **ORM Integration:** Uses SQLAlchemy for database operations.
- **URL Validation:** Uses Pydantic's `HttpUrl` to validate submitted URLs.
- **Web Interface:** Serves an `index.html` page through the root endpoint.
- **Database Management:** Includes an endpoint for deleting stored URL records.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | REST API framework |
| SQLAlchemy | Object Relational Mapper |
| SQLite | Persistent database storage |
| PyBase62 | Base62 encoding and decoding |
| Pydantic | URL validation |
| Uvicorn | ASGI application server |

## Project Structure

```text
URL-Shortener/
│
├── main.py             # FastAPI application and API routes
├── dbhandler.py        # Database operations
├── index.html          # Frontend interface
├── requirements.txt    # Project dependencies
├── README.md           # Documentation
└── *.db                # SQLite database (generated)
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd URL-Shortener
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the application

Using FastAPI CLI:

```bash
fastapi dev main.py
```

Alternatively, using Uvicorn:

```bash
uvicorn main:app --reload
```

The application will be available at:

**http://127.0.0.1:8000**

FastAPI automatically generates interactive API documentation at:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

---

## API Documentation

### 1. Home

| Property | Value |
|---|---|
| Endpoint | `/` |
| Method | `GET` |
| Description | Serves the frontend HTML page. |

**Example:**

```http
GET http://127.0.0.1:8000/
```

Returns the `index.html` file using FastAPI's `FileResponse`.

### 2. Shorten URL

| Property | Value |
|---|---|
| Endpoint | `/shorten` |
| Method | `POST` |
| Parameter | `org_url` |
| Type | `HttpUrl` |

Accepts a URL, checks whether it already exists in the database, and generates a Base62 short code.

**Example Request:**

```http
POST http://127.0.0.1:8000/shorten?org_url=https://www.google.com
```

**Example Response:**

```json
{
    "response": "3F"
}
```

The returned value represents the Base62-encoded database ID associated with the original URL.

### 3. Retrieve Original URL

| Property | Value |
|---|---|
| Endpoint | `/retrieve` |
| Method | `GET` |
| Parameter | `short_url` |
| Type | `String` |

Accepts a Base62 identifier, decodes it into the original database ID, and retrieves the corresponding URL.

**Example Request:**

```http
GET http://127.0.0.1:8000/retrieve?short_url=3F
```

**Example Response:**

```json
{
    "response": "https://www.google.com"
}
```

If the short code does not exist:

```json
{
    "message": "Cant find your link"
}
```

### 4. Destroy Database

| Property | Value |
|---|---|
| Endpoint | `/bigredbutton` |
| Method | `DELETE` |
| Parameter | `confirmation` |
| Type | `Boolean` |

Deletes stored URL data by calling `destroy_db()` in the database handler.

**Example Request:**

```http
DELETE http://127.0.0.1:8000/bigredbutton?confirmation=true
```

**Response:**

```json
{
    "message": "Mission Failed, Well get it next time!",
    "Music": "SAD"
}
```

If confirmation is false:

```json
{
    "message": "Crisis averted! Good job agent 007"
}
```

> **Warning:** This is a destructive endpoint. It should be protected with authentication and authorization before deployment. It should not be publicly accessible.

---

## How It Works

### URL Shortening Workflow

1. The user submits an original URL through `/shorten`.
2. Pydantic validates the submitted URL.
3. The application checks whether the URL already exists in the database.
4. If it exists, the existing database ID is retrieved.
5. Otherwise, the URL is inserted into the database and a new ID is generated.
6. The database ID is encoded using Base62.
7. The resulting short code is returned.

### URL Retrieval Workflow

1. The user submits a Base62 short code through `/retrieve`.
2. The application decodes the short code into its original numerical ID.
3. The database handler searches for the corresponding record.
4. The original URL is returned if a matching record exists.

---

## Base62 Encoding

Base62 represents numerical values using 62 characters:

| Character Set | Count |
|---|---:|
| A-Z | 26 |
| a-z | 26 |
| 0-9 | 10 |
| **Total** | **62** |

Instead of exposing numerical database IDs directly, the application encodes them into shorter strings.

**Example:**

```text
Original URL:
https://www.google.com

Database ID:
123 (illustrative)

Base62 Encoded ID:
3F (illustrative)

Returned Short Code:
3F
```

The actual encoded value depends on the database-generated ID.

---

## Database

The application uses **SQLite** for persistent storage and **SQLAlchemy** for database interactions.

The database handler (`dbhandler.py`) manages:

- Checking whether