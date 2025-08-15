Local RAG with Llama.cpp

This project demonstrates a Retrieval-Augmented Generation (RAG) system that combines a local language model with both a document knowledge base and a web search functionality. It is designed to answer user queries by first searching a local document and, if no answer is found, performing a web search to provide a comprehensive response. The results are then compiled into a detailed report and exported in both Excel and PDF formats.

Features

    Local LLM Integration: Uses llama.cpp to run a large language model (LLM) locally, ensuring data privacy and offline functionality.

    Multi-Document Support: Can process documents in .txt, .pdf, and .csv formats.

    Vector Database: Utilizes ChromaDB to create a vector store from your documents, enabling efficient semantic search.

    Hybrid Retrieval: Prioritizes answers from the provided documents. If the document-based answer is insufficient or absent, it falls back to a web search using DuckDuckGo Search.

    Automated Reporting: Generates a comprehensive report of queries and answers, exporting the findings to:

        Excel (.xlsx): A structured spreadsheet for easy data analysis.

        PDF (.pdf): A formatted, readable report suitable for sharing.

Prerequisites

Before running the script, ensure you have the following installed:

    Python 3.x

    A llama.cpp model file: The script is configured to use tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf. You can download this or any other compatible .gguf model.

    Required Python libraries: All necessary libraries are listed in the code. You can install them using pip:

Bash

pip install -r requirements.txt

You will also need to create a .env file for any environment variables, although the provided script doesn't explicitly use one for API keys, it is a good practice for project setup.

Setup and Usage

1. Download the LLM Model

Place your .gguf model file in the specified path. In the provided code, the path is set to /home/mathavan/llama.cpp/models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf. Adjust this path in the main() function if your model is located elsewhere.

2. Prepare Your Documents

Create a docs folder in the project's root directory and place your documents inside. The example script is set to use a file named data.txt.

3. Run the Script

Execute the main.py script from your terminal:
Bash

python main.py

The script will:

    Load the LLM model.

    Load and process the documents.

    Create a vector database.

    Run the pre-defined queries.

    Display the answers from both the documents and the web.

    Generate AI_Findings_Report.xlsx and AI_Findings_Report.pdf in the project directory.