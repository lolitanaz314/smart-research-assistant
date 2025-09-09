import os
from dotenv import load_dotenv  # pyright: ignore[reportMissingImports]
from langchain.text_splitter import CharacterTextSplitter  # pyright: ignore[reportMissingImports]
from langchain_community.document_loaders import PyPDFLoader  # pyright: ignore[reportMissingImports]
from langchain.vectorstores import FAISS  # pyright: ignore[reportMissingImports]
from langchain.embeddings.openai import OpenAIEmbeddings  # pyright: ignore[reportMissingImports]
from langchain.chains import RetrievalQA  # pyright: ignore[reportMissingImports]
from langchain.chat_models import ChatOpenAI  # pyright: ignore[reportMissingImports]

# process the PDF into chunks
def process_pdf(file_bytes: bytes):
    # (simple text extract for now — you can add PyPDF2 or pdfplumber later)
    raw_text = file_bytes.decode("utf-8", errors="ignore")
    
    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )

    chunks = text_splitter.split_text(raw_text)
    return [Document(page_content=chunk) for chunk in chunks]

# query the chunks with LLM
def answer_query(chunks, question):
    llm = OpenAI(temperature=0)  # make sure OPENAI_API_KEY is set in env
    chain = load_qa_chain(llm, chain_type="stuff")
    return chain.run(input_documents=chunks, question=question)