URL Shortener

A lightweight URL Shortener built using Python, FastAPI, SQLAlchemy, SQLite, and Base62 encoding.

This application converts long URLs into shorter, compact identifiers using Base62 encoding. It stores URLs in an SQLite database and allows users to retrieve the original URLs using their generated short codes.

🚀 Features
URL Shortening: Converts long URLs into compact Base62-encoded identifiers.
Duplicate URL Detection: Checks whether a URL already exists before inserting it into the database.
URL Retrieval: Decodes short codes and retrieves the corresponding original URLs.
Persistent Storage: Uses SQLite to store URL mappings.
SQLAlchemy ORM: Handles database operations.
REST API: Provides endpoints using FastAPI.
Database Management: Includes an endpoint to delete stored URL data.
🛠️ Technology Stack
Technology	Purpose
Python	Core programming language
FastAPI	REST API framework
SQLAlchemy	Object Relational Mapper (ORM)
SQLite	Database storage
PyBase62	Base62 encoding and decoding
Uvicorn	ASGI application server
📁 Project Structure
text
URL-Shortener/
│
├── main.py             # FastAPI application
├── dbhandler.py        # SQLite and SQLAlchemy operations
├── requirements.txt    # Project dependencies
├── README.md           # Project documentation
└── *.db                # SQLite database file (generated)

⚙️ Installation and Setup
1. Clone the Repository
bash
git clone <your-repository-url>
cd URL-Shortener

2. Create a Virtual Environment
bash
python -m venv venv


Activate the virtual environment:

Windows:

bash
venv\Scripts\activate


Linux / macOS:

bash
source venv/bin/activate

1. Install Dependencies

Install the required packages:

bash
pip install -r requirements.txt

2. Run the Application

Start the FastAPI application:

bash
fastapi dev main.py

The application will be available at:

text
http://127.0.0.1:8000

📦 Dependencies

Refer requirements.txt file

Note: Base 62 encoding used in this version

📡 API Documentation
1. Home Endpoint
Endpoint: /
Method: POST
Description: Returns a welcome message.

Example Request:

http
POST http://127.0.0.1:8000/


Response:

json
{
    "message": "welcome to shorten-url"
}

2. Shorten URL
Endpoint: /shorten
Method: POST
Description: Converts an original URL into a Base62-encoded identifier.

Parameter:

Parameter	Type	Description
org_url	String	Original URL to shorten

Example Request:

http
POST http://127.0.0.1:8000/shorten?org_url=https://www.google.com


Response:

json
{
    "response": "3F"
}


The response 3F represents the Base62-encoded database ID associated with the original URL.

3. Retrieve Original URL
Endpoint: /retrieve
Method: GET
Description: Decodes a Base62 identifier and retrieves the corresponding original URL.

Parameter:

Parameter	Type	Description
short_url	String	Base62-encoded identifier

Example Request:

http
GET http://127.0.0.1:8000/retrieve?short_url=3F


Response:

json
{
    "response": "https://www.google.com"
}


If the short code does not exist:

json
{
    "message": "Cant find your link"
}

4. Destroy Database
Endpoint: /bigredbutton
Method: DELETE
Description: Deletes stored URL data by calling the database handler's destroy_db() function.

Example Request:

http
DELETE http://127.0.0.1:8000/bigredbutton


Note: This endpoint is destructive. It should be protected with authentication and authorization before deployment.

🔄 How It Works
URL Shortening Workflow
The user submits an original URL through the /shorten endpoint.
The application checks whether the URL already exists in the SQLite database.
If the URL exists, its existing database ID is retrieved.
Otherwise, the URL is stored using SQLAlchemy, and a database ID is generated.
The database ID is encoded using Base62.
The resulting short code is returned to the user.
URL Retrieval Workflow
The user provides a Base62-encoded identifier through /retrieve.
The application decodes the identifier into its original database ID.
SQLAlchemy queries the SQLite database using that ID.
The original URL is returned if a matching record exists.
🔢 Base62 Encoding

Base62 encoding represents numerical values using 62 characters:

A-Z – 26 uppercase letters.
a-z – 26 lowercase letters.
0-9 – 10 numerical digits.

Instead of exposing database IDs directly, the application encodes them into shorter strings.

Example:

text
Original URL:
https://www.google.com

Database ID:
123 (illustrative)

Base62 Encoded ID:
3F (actual project example)

Short Code:
3F


The database ID above is illustrative; the actual ID depends on the database record.

🗄️ Database

The application uses SQLite for persistent URL storage and SQLAlchemy for database interactions.

👨‍💻 Author

Developed using Python, FastAPI, SQLAlchemy, SQLite, and Base62 encoding.

Project Goal: Build a simple and efficient URL-shortening service while understanding REST APIs, database operations, ORM concepts, and encoding techniques.

