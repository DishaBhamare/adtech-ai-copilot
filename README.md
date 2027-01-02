# AdTech AI Copilot 🚀

An AI-powered assistant designed to help advertising technology teams understand AdTech concepts, retrieve information from technical documents, and analyze advertising campaign performance.

## 📌 About the Project

AdTech AI Copilot is a Generative AI application that explores how Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and function calling can be used to solve practical problems in the AdTech domain.

The application combines document-based knowledge retrieval with data-driven campaign analysis, allowing users to ask questions about advertising concepts and campaign performance through an interactive chat interface.

Built using Python, Streamlit, Google's Gemini API, and MongoDB Atlas.

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Frontend:** Streamlit
- **LLM:** Google Gemini API
- **Database:** MongoDB Atlas
- **Data Processing:** Pandas
- **PDF Processing:** PyPDF
- **Embeddings:** Gemini API
- **Version Control:** Git & GitHub

## ✅ Features Implemented

### 1. AI-Powered AdTech Assistant
- Integrated Google Gemini API.
- Built an interactive chat interface using Streamlit.
- Implemented conversation history and session-based memory.
- Added question rewriting to support contextual follow-up questions.

### 2. Document-Based Question Answering (RAG)
- Upload AdTech PDF documents.
- Extract text and divide documents into smaller chunks.
- Generate embeddings for document chunks.
- Store document data and embeddings in MongoDB Atlas.
- Retrieve relevant chunks using cosine similarity.
- Generate context-grounded answers using Gemini.
- Display document references and page information.

### 3. Campaign Analytics
- Upload campaign performance data through CSV files.
- Calculate CTR, CPC, and CPM.
- Display campaign performance data and visualizations.
- Identify campaigns with the highest or lowest metrics.
- Compare campaign performance.

### 4. Function Calling
Implemented Gemini function calling with backend functions for:
- Campaign insights.
- Individual campaign details.
- Campaign comparisons.
- Campaign recommendations.
- Campaign summaries.

This allows numerical campaign calculations to be handled by Python functions rather than relying entirely on LLM-generated calculations.

### 5. Combined Question Answering
- Route questions to document data, campaign data, or both.
- Combine retrieved document information with campaign analytics.
- Handle questions involving both advertising concepts and campaign metrics.

## 🧠 Key Concepts Explored

- Generative AI and Large Language Models
- Prompt Engineering
- Retrieval-Augmented Generation (RAG)
- Text Chunking and Embeddings
- Cosine Similarity and Semantic Retrieval
- Vector Databases
- LLM Function Calling
- Conversation Memory
- Hallucination Control
- Contextual Question Rewriting

## 📁 Project Structure

```text
adtech-ai-copilot/
│
├── data/
│   ├── datasets/
│   └── documents/
│
├── services/
│   ├── answer_service.py
│   ├── campaign_ai.py
│   ├── campaign_analytics.py
│   ├── campaign_tools.py
│   ├── combined_answer.py
│   ├── database.py
│   ├── document_processor.py
│   ├── embedding_service.py
│   ├── question_rewriter.py
│   ├── retrieval.py
│   ├── similarity.py
│   └── source_router.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/DishaBhamare/adtech-ai-copilot.git
   ```

2. Navigate to the project directory:

   ```bash
   cd adtech-ai-copilot
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate the virtual environment:

   **Windows:**
   ```bash
   venv\Scripts\activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Create a `.env` file in the project root:

   ```env
   GEMINI_API_KEY=your_gemini_api_key
   MONGODB_URI=your_mongodb_connection_string
   ```

7. Run the application:

   ```bash
   streamlit run app.py
   ```

## 🎯 Project Goal

To explore practical applications of Generative AI in advertising technology by developing an assistant that combines document-based knowledge retrieval, LLM-powered responses, and data-driven campaign analytics.

---

**Status:** 🚧 In Development