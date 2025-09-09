from fastapi import FastAPI, UploadFile, Form  # pyright: ignore[reportMissingImports]
from fastapi.responses import JSONResponse  # pyright: ignore[reportMissingImports]
from document_handler import process_pdf, answer_query

app = FastAPI()

# In-memory store for processed documents
documents_store = {}

@app.get("/")
async def root():
    return {"message": "Welcome to Smart Research Assistant 🚀"}


@app.post("/upload-pdf/")
async def upload_pdf(file: UploadFile):
    try:
        contents = await file.read()
        text_chunks = process_pdf(contents)  # from your document_handler.py
        documents_store[file.filename] = text_chunks
        return {"filename": file.filename, "chunks": len(text_chunks)}
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})


@app.post("/query/")
async def query_pdf(filename: str = Form(...), question: str = Form(...)):
    if filename not in documents_store:
        return JSONResponse(status_code=404, content={"error": "File not found"})
    
    try:
        chunks = documents_store[filename]
        answer = answer_query(chunks, question)  # from your document_handler.py
        return {"filename": filename, "question": question, "answer": answer}
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})