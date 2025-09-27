# Workflow Documentation

This document describes the workflow of the Legal Data Automation Agent web application.

## Application Workflow

1. **Homepage (`/`)**
    - Checks the SQLite database for existing entries.
    - If no entries exist, displays a message and upload form for Finance, Tax, and Intellectual Property documents.
    - If entries exist, displays a welcome message, total case count, link to view all entries, and upload form.

2. **Upload Document (`/upload/`)**
    - User uploads a PDF document via the form.
    - The file is saved to the `uploaded_docs` directory.
    - Displays a processing message.
    - Calls `process_and_store_pdf` to extract and store relevant details from the PDF into the SQLite database.
    - Displays the extracted data as an HTML table.

3. **View All Entries (`/view`)**
    - Displays all database entries in an HTML table.

4. **API Endpoint (`/GET`)**
    - Returns all database entries as JSON for programmatic access.

---

## Mermaid Diagram

```mermaid
graph TD
    A[Homepage /] -->|No entries| B[Show upload form]
    A -->|Entries exist| C[Show welcome, count, upload form, view link]
    B --> D[User uploads PDF]
    C --> D
    D --> E[Save file to uploaded_docs]
    E --> F[Process and extract data]
    F --> G[Insert data into SQLite]
    G --> H[Show extracted data as table]
    C --> I[View all entries /view]
    I --> J[Show all entries as table]
    C --> K[API endpoint /GET]
    K --> L[Return all entries as JSON]
```

---

## File Structure
- `main.py`: Entry point, handles routing and UI.
- `serve_data.py`: Data extraction, parsing, and database operations.
- `create_schema.py`: Initializes the SQLite schema.
- `pdf_data_extractor.py`: Extracts text from PDF files.
- `uploaded_docs/`: Stores uploaded documents.

---

## Usage
- Run the app: `python main.py`
- Visit the homepage in your browser to upload and view documents.
- All workflow steps are automated and visible via the web interface.
