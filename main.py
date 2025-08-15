import os
from dotenv import load_dotenv
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from langchain_community.document_loaders import TextLoader
from langchain_community.document_loaders.pdf import PyPDFLoader
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain_community.llms import LlamaCpp
from ddgs import DDGS

load_dotenv()

def init_llama(model_path: str, n_ctx: int = 2048, temperature: float = 0):
    return LlamaCpp(model_path=model_path, n_ctx=n_ctx, temperature=temperature)

def load_document(file_path: str):
    ext = file_path.split(".")[-1].lower()
    if ext == "txt":
        loader = TextLoader(file_path)
    elif ext == "pdf":
        loader = PyPDFLoader(file_path)
    elif ext == "csv":
        loader = CSVLoader(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")
    return loader.load()

def split_documents(docs, chunk_size: int = 500, chunk_overlap: int = 50):
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    return splitter.split_documents(docs)

def create_vector_db(docs, model_name: str = "sentence-transformers/all-MiniLM-L6-v2", collection_name: str = "my_docs"):
    embeddings = HuggingFaceEmbeddings(model_name=model_name)
    return Chroma.from_documents(docs, embeddings, collection_name=collection_name)

def build_qa_chain(vector_db, llm):
    retriever = vector_db.as_retriever()
    return RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=retriever)

def duckduckgo_search(query: str, max_results: int = 3):
    with DDGS() as ddgs:
        results = ddgs.text(query, max_results=max_results)
        return "\n".join([f"{r['title']}: {r['url']}" for r in results])

def get_answers(qa_chain, queries: list):
    report_data = []
    for query in queries:
        doc_answer = qa_chain.run(query)
        web_answer = duckduckgo_search(query) if not doc_answer.strip() or "I don't know" in doc_answer else "Answer found in documents"
        final_answer = f"Answer from documents:\n{doc_answer}\n\nAnswer from web search:\n{web_answer}"
        print(f"\nQuery: {query}\n{final_answer}\n{'-'*80}")
        report_data.append({"Query": query, "Answer": final_answer})
    return report_data

def export_to_excel(report_data, file_name="AI_Findings_Report.xlsx"):
    df = pd.DataFrame(report_data)
    df.to_excel(file_name, index=False)
    print(f"Excel report saved as {file_name}")

def export_to_pdf(report_data, file_name="AI_Findings_Report.pdf"):
    c = canvas.Canvas(file_name, pagesize=A4)
    width, height = A4
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "AI Findings Report")
    c.setFont("Helvetica", 12)
    y = height - 80
    for item in report_data:
        c.drawString(50, y, f"Query: {item['Query']}")
        y -= 20
        for line in item['Answer'].split("\n"):
            if y < 50:
                c.showPage()
                y = height - 50
                c.setFont("Helvetica", 12)
            c.drawString(60, y, line)
            y -= 15
        y -= 10
    c.save()
    print(f"PDF report saved as {file_name}")

def main():
    llama_model_path = "/home/mathavan/llama.cpp/models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf"
    file_path = "docs/data.txt"
    queries = [
        "tell me about Nokia 3310 mobile",
        "specifications of Motorola Razr V3",
        "Sony Ericsson K750 features"
    ]

    local_llm = init_llama(llama_model_path)
    docs = load_document(file_path)
    split_docs = split_documents(docs)
    vector_db = create_vector_db(split_docs)
    qa_chain = build_qa_chain(vector_db, local_llm)
    report_data = get_answers(qa_chain, queries)
    export_to_excel(report_data)
    export_to_pdf(report_data)

if __name__ == "__main__":
    main()
