# RAG-based Intelligent Chatbot

This project is a Retrieval-Augmented Generation (RAG) system that scrapes data from a website, stores it in a vector database, and allows users to query that data using the **Qwen2.5-7B** model via Hugging Face.

## 🚀 Technologies Used
* **FastAPI**: For building the web API.
* **LangGraph**: For managing conversation flow and state.
* **LangChain**: For text processing and AI tool orchestration.
* **ChromaDB**: As a vector store for data persistence and retrieval.
* **Hugging Face Inference API**: To run the Large Language Model (LLM).
* **BeautifulSoup**: For web scraping.



## ⚙️ Installation & Setup

### 1. Install Dependencies
Ensure you have Python installed, then run:
```bash
pip install -r requirements.txt
2. Environment Variables
Create a .env file in the root directory and add your Hugging Face token:

مقتطف الرمز
HF_TOKEN=your_huggingface_token_here
3. Data Scraping
Run the scraper to fetch data from the target website:

Bash
python scraper.py
4. Data Ingestion
Process the scraped data and build the vector database:

Bash
python ingest.py
5. Start the Server
Run the FastAPI application:

Bash
python main.py
The API will be available at: http://127.0.0.1:8000

🛠️ How it Works
Retrieval: The system uses the all-MiniLM-L6-v2 model to convert user queries into embeddings and find the most relevant context.

Generation: It utilizes Qwen/Qwen2.5-7B-Instruct to generate precise answers based strictly on the provided context.

State Management: LangGraph manages the ChatState, ensuring that conversation history is maintained during the session.
