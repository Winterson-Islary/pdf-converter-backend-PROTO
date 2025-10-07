# PDF to Markdown Backend
This project is a prototypical backend service for an AI conversational tutoring system. It provides a robust API endpoint to handle the upload of PDF course materials, convert them into a clean Markdown format, and save them to the server's file system for later use.

This service is built with modern, high-performance Python tools, including the FastAPI framework for the web server and uv for environment and package management.

## Features

* FastAPI Integration: A modern, high-performance web framework for building APIs with Python.

* PDF to Markdown Conversion: Utilizes the docling library to parse and convert PDF documents.

* Smart Naming: Intelligently extracts the lesson name from the PDF's metadata, with a fallback to the original filename.

* Structured Storage: Automatically creates a structured directory (content/<lesson_name>/) and saves the converted content as lesson.md.

* Modern Tooling: Uses uv for fast and efficient project setup and dependency management.

* CORS Enabled: Pre-configured with CORS middleware to allow requests from any origin, making frontend integration seamless.

## Tech Stack

* Backend: Python 3.8+

* Framework: FastAPI

* Web Server: Uvicorn

* PDF Conversion: docling

* PDF Metadata: PyPDF2

* Environment/Package Manager: uv

## Setup and Installation

Follow these steps to get the backend server running locally.

### Prerequisites

* Python 3.8 or newer.

* uv must be installed on your system.

```bash
# On macOS / Linux
curl -LsSf [https://astral.sh/uv/install.sh](https://astral.sh/uv/install.sh) | sh
```

```powershell
# On Windows
powershell -c "irm [https://astral.sh/uv/install.ps1](https://astral.sh/uv/install.ps1) | iex"
```

## 1. Clone the Repository

``
git clone <your-repository-url>
cd <your-repository-directory>
``

## 2. Create Virtual Environment & Install Dependencies

**uv** simplifies this process by handling both environment creation and package installation.

### Create the .venv virtual environment

``
uv venv
``

### Install all required packages from requirements.txt

``
uv pip install -r requirements.txt
``

## 3. Run the Server

Start the FastAPI application using the uv run command. This is the recommended method as it correctly executes uvicorn from within the virtual environment without needing to manually activate it.

The ``--reload`` flag enables hot-reloading, which is ideal for development.

``uv run uvicorn main:app --reload``

The server will be live and accessible at ``http://127.0.0.1:8000``.

## API Documentation

The service exposes a single endpoint for converting PDFs.

**POST** ``/convert-pdf/``
This endpoint processes an uploaded PDF file.

* **Request Body**: ``multipart/form-data``

  * file: The PDF file to be uploaded.

* **Success Response** (``200 OK``):
  
``
{
  "message": "File 'My Awesome Course.pdf' converted and saved successfully.",
  "lesson_name": "My_Awesome_Course",
  "saved_path": "content/My_Awesome_Course/lesson.md"
}``

* **Error Responses**:

  * ``400 Bad Request``: If the uploaded file is not a PDF.

  * ``500 Internal Server Error``: If an unexpected error occurs during conversion or file processing.

### Example Usage (``curl``)

You can easily test the endpoint from your terminal. Make sure you have a PDF file (e.g., course_material.pdf) in the same directory.

``curl -X POST -F "file=@course_material.pdf" [http://127.0.0.1:8000/convert-pdf/](http://127.0.0.1:8000/convert-pdf/)``

### Troubleshooting

[WinError 1314] A required privilege is not held by the client
This is a common permissions issue on Windows that occurs when the docling library (via Hugging Face) tries to create symbolic links in its cache.

**Solution**: Enable Developer Mode in your Windows settings. This is the recommended, permanent fix for modern development on Windows.

1. ``Open Settings > Privacy & security > For developers``.

2. Toggle Developer Mode to On.

3. Restart your terminal or computer.