AI Document Intelligence System



An AI-powered application that allows users to upload PDF documents, generate summaries, and ask questions about document content using Google Gemini AI.



Features



\- Upload PDF documents.

\- Extract text from PDFs using PyMuPDF.

\- Generate AI-powered document summaries.

\- Ask questions about uploaded documents.

\- Get intelligent answers using Google Gemini API.

\- Simple and user-friendly web interface.



Technologies Used



\- Python

\- FastAPI

\- Google Gemini API

\- PyMuPDF

\- HTML

\- CSS

\- JavaScript



Project Structure



AI-document-intelligence/

│

├── backend/

│   └── main.py

│

├── Frontend/

│   ├── index.html

│   ├── style.css

│   └── script.js

│

├── main.py

├── README.md

└── .gitignore



Installation and Setup



1\. Clone the repository:



git clone https://github.com/KBVarunKumarReddy/AI-document-intelligence.git



2\. Navigate to the project folder:



cd AI-document-intelligence



3\. Create and activate a virtual environment:



python -m venv venv



Windows:



venv\\Scripts\\activate



4\. Install required packages:



pip install fastapi uvicorn google-genai pymupdf python-dotenv python-multipart



5\. Create a ".env" file in the project root and add your Gemini API key:



GEMINI\_API\_KEY=your\_gemini\_api\_key



6\. Start the application:



uvicorn backend.main:app --reload



7\. Open the application:



http://127.0.0.1:8000



API Documentation



FastAPI Swagger documentation:



http://127.0.0.1:8000/docs



Future Enhancements



\- Retrieval-Augmented Generation (RAG)

\- Vector database integration

\- Support for multiple document formats

\- Advanced document question answering

&#x20;      

Author



KBVarunKumarReddy
## Project Screenshot

![AI Document Intelligence](ai-document-intelligence.png)

