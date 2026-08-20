from fastapi import FastAPI, UploadFile, File
from app.url_loader import read_url
from app.pdf_loader import read_pdf
from app.rag import load_document, document_sources,  ask_document, clear_documents
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI(
    title="AI Document Assistant",
    version="1.0.0",
    description="An AI assistant that answers questions from PDFs and URLs."
)

app.mount(
    "/static",
    StaticFiles(directory="frontend"),
    name="static"
)

@app.get("/")
def serve_frontend():
    return FileResponse("frontend/index.html")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Welcome to AI Document Assistant 🚀"
    }

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    
    file_path = f"docs/{file.filename}"

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    text = read_pdf(file_path)

    load_document(text, file.filename)

    return {
    "filename": file.filename,
    "characters_extracted": len(text),
    "message": "Document uploaded and processed successfully."
}


@app.post("/url")
async def read_webpage(url: str):
    text = read_url(url)

    load_document(text, url)

    return {
        "url": url,
        "characters_extracted": len(text),
        "message": "URL content loaded into the document store."
    }

@app.post("/ask")
async def ask_question(question: str):

    result = ask_document(question)

    return {
        "question": question,
        "answer": result["answer"],
        "sources": result["sources"]
    }

@app.get("/documents")
def get_documents():
    unique_documents = []

    for source in document_sources:
        if source not in unique_documents:
            unique_documents.append(source)

    return {
        "documents": unique_documents
    }
@app.delete("/documents")
def clear_all_documents():
    clear_documents()

    return {
        "message": "All documents cleared successfully."
    }