""" main.py
    This file contains the core FastAPI application for converting PDFs to Markdown using docling.
"""

import os
import re
import uuid
from docling.document_converter import DocumentConverter
import PyPDF2
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware

# --- FastAPI App Initialization ---
# The 'app' object must be at the top level for Uvicorn to find it.
app = FastAPI(
    title="PDF Conversion Service",
    description="An API to convert PDF course materials into Markdown using the docling library and save them.",
    version="1.2.0"
)

# --- CORS Middleware ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Storage Configuration ---
CONTENT_DIR = "content"
TEMP_DIR = "temp_files"
os.makedirs(CONTENT_DIR, exist_ok=True)
os.makedirs(TEMP_DIR, exist_ok=True)


def sanitize_filename(name: str) -> str:
    """
    A helper function to remove invalid characters from a string to make it a valid
    directory or file name. This is a crucial security and stability measure.
    """
    # Remove the .pdf extension if it exists
    if name.lower().endswith('.pdf'):
        name = name[:-4]
    # Replace spaces and invalid characters with underscores
    return re.sub(r'[^a-zA-Z0-9_-]', '_', name)


# --- API Endpoint Definition ---
@app.post("/convert-pdf/", tags=["PDF Conversion"])
async def convert_pdf_to_markdown(file: UploadFile = File(...)):
    """
    This endpoint accepts a PDF file, converts it to Markdown, and saves it
    to a directory named after the lesson's title.

    - **file**: The PDF file to be converted.
    """
    # 1. --- Input Validation ---
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Invalid file type. Please upload a PDF."
        )

    # 2. --- File Handling ---
    job_id = str(uuid.uuid4())
    pdf_path = os.path.join(TEMP_DIR, f"{job_id}.pdf")

    try:
        # Save the uploaded PDF to our temporary directory to work with it.
        with open(pdf_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)

        # 3. --- Extract Lesson Name from PDF Metadata ---
        lesson_name = None
        try:
            with open(pdf_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                meta = reader.metadata
                if meta and meta.title:
                    lesson_name = meta.title
        except Exception as e:
            print(f"Could not read PDF metadata for {file.filename}: {e}")

        # Fallback to filename if no title is found in metadata
        if not lesson_name:
            lesson_name = file.filename

        sanitized_lesson_name = sanitize_filename(lesson_name)

        # 4. --- The Conversion Process (Using your specific docling logic) ---
        print(
            f"Running docling conversion for lesson: {sanitized_lesson_name}...")
        converter = DocumentConverter()
        result = converter.convert(pdf_path)
        markdown_content = result.document.export_to_markdown()
        print("docling conversion completed successfully.")

        # 5. --- Store the Markdown Content ---
        lesson_dir = os.path.join(CONTENT_DIR, sanitized_lesson_name)
        os.makedirs(lesson_dir, exist_ok=True)
        markdown_file_path = os.path.join(lesson_dir, "lesson.md")

        with open(markdown_file_path, "w", encoding="utf-8") as f:
            f.write(markdown_content)
        print(f"Markdown content saved to: {markdown_file_path}")

        # 6. --- Return the Success Response ---
        return {
            "message": f"File '{file.filename}' converted and saved successfully.",
            "lesson_name": sanitized_lesson_name,
            "saved_path": markdown_file_path
        }

    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise HTTPException(
            status_code=500, detail=f"An unexpected error occurred: {str(e)}") from e

    finally:
        # 7. --- Cleanup ---
        # The service cleans up the temporary PDF file.
        if os.path.exists(pdf_path):
            os.remove(pdf_path)
        print(f"Cleaned up temporary PDF for job {job_id}.")
