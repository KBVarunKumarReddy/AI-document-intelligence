import os
import asyncio
import time
from dotenv import load_dotenv
from google import genai
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import fitz
from pydantic import BaseModel


BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

load_dotenv(os.path.join(BASE_DIR, ".env"))

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

app = FastAPI()

FRONTEND_DIR = os.path.join(BASE_DIR, "Frontend")

app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR),
    name="static"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
uploaded_document_text = ""
class ChatRequest(BaseModel):
    question: str
    history:list[dict[str,str]]=[]


@app.get("/")
def home():
    frontend_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "Frontend",
        "index.html"
    )
    return FileResponse(frontend_path)

@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
    global uploaded_document_text
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF file"
        )

    content = await file.read()

    try:
        document = fitz.open(stream=content, filetype="pdf")
        text = "\n".join(
            page.get_text() for page in document
        )
        document.close()
        uploaded_document_text = text

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    if not text.strip():
        raise HTTPException(
            status_code=400,
            detail="No readable text found in PDF"
        )

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=(
                "Summarize this document clearly and list "
                f"its key points:\n\n{text}"
            )
        )

        summary = response.text

    except Exception as e:
        raise HTTPException(
            status_code=502,
            detail=f"Gemini summary generation failed: {str(e)}"
        )

    return {
        "filename": file.filename,
        "text": text,
        "summary": summary,
        "message": "PDF processed successfully"
    }
@app.post("/chat")
def chat_with_pdf(request: ChatRequest):

    if not uploaded_document_text.strip():
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF first"
        )

    try:
        prompt = f"""
        Answer the user's question based only
        on the following document.

        If the answer is not available in the
        document, clearly mention that.

        DOCUMENT:
        {uploaded_document_text}

        PREVIOUS CONVERSATION:
        {request.history}

        USER QUESTION:
        {request.question}
        """

        response = None

        for attempt in range(3):
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash",
                    contents=prompt
                )
                break
            except Exception as e:
                if attempt == 2:
                    raise e
                time.sleep(2 ** (attempt + 1))

        return {
            "question": request.question,
            "answer": response.text
        }

    except Exception as e:
        raise HTTPException(
            status_code=502,
            detail=f"Gemini chat failed: {str(e)}"
        )


@app.get("/test-gemini")
def test_gemini():
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents="Reply with exactly: Gemini connected successfully"
    )

    return {"response": response.text}