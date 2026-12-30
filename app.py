import hashlib
from services.document_processor import extract_text, chunk_text
from services.embedding_service import generate_embedding
from services.retrieval import retrieve_relevant_chunks
from services.answer_service import generate_answer

import streamlit as st
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client
# (Gemini client is initialized inside answer_service.py)

# Store chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

st.title("AdTech AI Copilot")
st.write("Your AI-powered advertising assistant.")

uploaded_file = st.file_uploader(
    "Upload an AdTech PDF",
    type=["pdf"]
)

if "documents" not in st.session_state:
    st.session_state.documents = []

if "processed_file_hash" not in st.session_state:
    st.session_state.processed_file_hash = None

if uploaded_file is not None:
    current_file_hash = hashlib.sha256(
        uploaded_file.getvalue()
    ).hexdigest()

    if current_file_hash != st.session_state.processed_file_hash:

        content = extract_text(uploaded_file)
        chunks = chunk_text(content)

        new_documents = []

        for chunk in chunks:
            embedding = generate_embedding(chunk)

            new_documents.append({
                "text": chunk,
                "embedding": embedding
            })

        st.session_state.documents = new_documents
        st.session_state.processed_file_hash = current_file_hash
        st.session_state.uploaded_file_name = uploaded_file.name

        st.success("PDF processed successfully!")

question = st.chat_input("Ask an advertising-related question...")


if question:

    st.session_state.chat_history.append({
        "role": "user",
        "parts": [{"text": question}]
    })

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["parts"][0]["text"])

    try:
        if uploaded_file is not None:
            retrieved_chunks = retrieve_relevant_chunks(
                question,
                st.session_state.documents
            )

            if retrieved_chunks:
                answer = generate_answer(
                    question,
                    retrieved_chunks
                )

                st.write("**Sources:**")

                for chunk in retrieved_chunks:
                    st.info(
                        f"Document: {st.session_state.uploaded_file_name}\n\n"
                        f"Content: {chunk['text']}"
                    )

            else:
                answer = (
                    "The uploaded document does not contain enough "
                    "relevant information to answer this question."
                )

        else:
            answer = "Please upload an AdTech PDF first."

        with st.chat_message("model"):
            st.write(answer)

        st.session_state.chat_history.append({
            "role": "model",
            "parts": [{"text": answer}]
        })

    except Exception as e:
        st.error(f"Something went wrong: {e}")

