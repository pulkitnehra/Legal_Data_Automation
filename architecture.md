
# Application Architecture

## How to View the Diagram
This diagram uses Mermaid syntax. To visualize it:
- Use a Markdown viewer or editor that supports Mermaid diagrams (e.g., VS Code with the "Markdown Preview Mermaid Support" extension, or GitHub).
- Or, copy the code below and paste it into https://mermaid.live/ for instant rendering.

## Architecture Diagram (Mermaid)
```mermaid
graph TD
    User("User") -->|Uploads Document| Backend("FastAPI Backend")
    Backend --> Storage("File Storage: uploaded_docs")
    Backend --> Parser("Document Parser: PDF/DOCX")
    Parser --> Extract("Data Extraction & Schema Mapping")
    Extract --> LLM("LLM Integration: Gemini API")
    LLM --> Chatbot("Chatbot Interface")
    Chatbot -->|Responses/Insights| User
    Extract --> DB("Database/Structured Output (optional)")

    subgraph External_Resources
        Gemini("Gemini API / LLM Service")
    end
    LLM --> Gemini
```

## Description
- **User**: Interacts with the system via a web interface or API to upload legal documents.
- **FastAPI Backend**: Handles file uploads, orchestrates parsing and extraction.
- **File Storage**: Stores uploaded documents for processing.
- **Document Parser**: Extracts text and metadata from PDF/DOCX files.
- **Data Extraction & Schema Mapping**: Maps extracted data to a structured schema.
- **LLM Integration**: Sends extracted data to Gemini API (or similar) for analysis and chatbot interaction.
- **Chatbot Interface**: Allows users to query and receive insights from the processed data.
- **Database/Structured Output**: (Optional) Stores extracted data for further analysis or reporting.
- **External Resources**: LLM services like Gemini API are used for advanced language understanding and interaction.
