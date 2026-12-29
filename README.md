# AdTech AI Copilot 🚀

An AI-powered assistant designed to help advertising technology teams understand AdTech concepts, explore advertising metrics, and retrieve information efficiently.

## 📌 About the Project

AdTech AI Copilot is a Generative AI project focused on exploring how Large Language Models (LLMs) can assist advertising technology teams.

The goal is to build an intelligent assistant that can answer AdTech-related questions, retrieve information from technical documents, and analyze advertising campaign performance.

The project is being developed as a learning prototype using Google's Gemini API.

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Frontend:** Streamlit
- **LLM:** Google Gemini API
- **Version Control:** Git & GitHub

## ✅ Features Implemented

- Integrated Google Gemini API for AI-generated responses.
- Configured system instructions to specialize the assistant in AdTech.
- Implemented conversation history.
- Added session-based memory using Streamlit Session State.
- Built an interactive chat interface.
- Added basic error handling for API requests.

## 🚧 Upcoming Features

- Retrieval-Augmented Generation (RAG) for answering questions using AdTech documents.
- Document upload and information retrieval.
- Embeddings and vector search.
- Campaign performance analysis using CSV datasets.
- Function calling for accurate advertising metric calculations.
- Source-based answers and hallucination control.

## 💡 Key Concepts Being Explored

- Generative AI and Large Language Models
- Prompt Engineering
- Retrieval-Augmented Generation (RAG)
- Embeddings and Vector Databases
- Function Calling
- Hallucination Control

## ⚙️ Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/DishaBhamare/adtech-ai-copilot.git
   ```

2. Navigate to the project directory:

   ```bash
   cd adtech-ai-copilot
   ```

3. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file in the project root and add your Gemini API key:

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

6. Run the Streamlit application:

   ```bash
   streamlit run app.py
   ```

## 🎯 Project Goal

To explore practical applications of Generative AI in the AdTech domain by building an assistant that combines document-based knowledge retrieval with data-driven campaign analysis.

---

**Status:** 🚧 In Development