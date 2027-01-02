
import hashlib
import os
import pandas as pd
import streamlit as st

from dotenv import load_dotenv

from services.database import insert_documents, get_documents
from services.document_processor import extract_text, chunk_text
from services.embedding_service import generate_embedding
from services.retrieval import retrieve_relevant_chunks
from services.answer_service import generate_answer
from services.question_rewriter import rewrite_question
from services.source_router import select_source
from services.combined_answer import generate_combined_answer
from services.campaign_tools import answer_with_campaign_tools

from services.campaign_analytics import (
    load_campaign_data,
    calculate_campaign_metrics,
    get_best_campaign,
    get_campaign_context
)

from services.campaign_ai import answer_campaign_question


# =====================================
# ENVIRONMENT VARIABLES
# =====================================

load_dotenv()

# api_key = os.getenv("GEMINI_API_KEY")


# =====================================
# INITIALIZE SESSION STATES
# =====================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "documents" not in st.session_state:
    st.session_state.documents = []

if "processed_file_hash" not in st.session_state:
    st.session_state.processed_file_hash = None


# =====================================
# APPLICATION TITLE
# =====================================

st.title("AdTech AI Copilot")
st.write("Your AI-powered advertising assistant.")


# =====================================
# PDF DOCUMENT UPLOAD AND RAG
# =====================================

uploaded_file = st.file_uploader(
    "Upload an AdTech PDF",
    type=["pdf"]
)

pdf_ready = False

if uploaded_file is not None:

    current_file_hash = hashlib.sha256(
        uploaded_file.getvalue()
    ).hexdigest()

    try:

        if current_file_hash != st.session_state.processed_file_hash:

            content = extract_text(uploaded_file)

            if not content:
                raise ValueError(
                    "The PDF contains no extractable text."
                )

            chunks = chunk_text(content)

            if not chunks:
                raise ValueError(
                    "No readable content found in the PDF."
                )

            new_documents = []

            with st.spinner(
                "Processing PDF and generating embeddings..."
            ):

                for chunk in chunks:

                    embedding = generate_embedding(
                        chunk["text"]
                    )

                    new_documents.append({
                        "text": chunk["text"],
                        "embedding": embedding,
                        "page": chunk["page"]
                    })

                insert_documents(
                    new_documents,
                    uploaded_file.name
                )

                st.session_state.documents = get_documents(
                    uploaded_file.name
                )

                st.session_state.processed_file_hash = current_file_hash
                st.session_state.uploaded_file_name = uploaded_file.name

            st.success("PDF processed successfully!")

        pdf_ready = True

    except Exception as e:

        st.error(f"PDF processing failed: {e}")


st.divider()


# =====================================
# CSV CAMPAIGN ANALYTICS
# =====================================

st.header("Campaign Analytics")

uploaded_csv = st.file_uploader(
    "Upload Campaign CSV",
    type=["csv"]
)

campaign_context = None
campaign_df = None
csv_ready = False

if uploaded_csv is not None:

    try:

        campaign_df = load_campaign_data(uploaded_csv)

        campaign_df = calculate_campaign_metrics(
            campaign_df
        )

        campaign_context = get_campaign_context(
            campaign_df
        )

        st.subheader("Campaign Performance")

        st.dataframe(campaign_df)

        st.subheader("Campaign CTR Comparison")

        st.bar_chart(
            campaign_df,
            x="campaign",
            y="CTR"
        )

        st.subheader("Campaign Summary")

        for index, row in campaign_df.iterrows():

            st.write(f"**{row['campaign']}**")

            st.write(
                f"CTR: {row['CTR']:.2f}%"
            )

            if pd.notna(row["CPC"]):

                st.write(
                    f"CPC: ₹{row['CPC']:.2f}"
                )

            else:

                st.write(
                    "CPC: Not available (zero clicks)"
                )

            st.write(
                f"CPM: ₹{row['CPM']:.2f}"
            )

            st.divider()

        best_campaign = get_best_campaign(
            campaign_df
        )

        st.success(
            f"Campaign with Highest CTR: {best_campaign}"
        )

        csv_ready = True

    except Exception as e:

        st.error(f"CSV processing failed: {e}")


# =====================================
# UNIFIED AI COPILOT CHAT
# =====================================

st.divider()

st.header("Ask Your AdTech AI Copilot")


# =====================================
# DISPLAY PREVIOUS CONVERSATION
# =====================================

for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):

        st.write(message["content"])

        if (
            message["role"] == "assistant"
            and message.get("sources")
        ):

            st.write("**Document Sources:**")

            for source in message["sources"]:

                st.info(
                    f"Document: {source['document']}\n\n"
                    f"Page: {source['page']}\n\n"
                    f"Content: {source['text']}"
                )


# =====================================
# CHAT INPUT
# =====================================

question = st.chat_input(
    "Ask about AdTech documents or campaign performance..."
)


if question:

    st.session_state.chat_history.append({
        "role": "user",
        "content": question
    })

    try:

        answer = ""
        sources = []

        # =====================================
        # BOTH PDF AND CSV UPLOADED
        # =====================================

        if csv_ready and pdf_ready:

            previous_history = (
                st.session_state.chat_history[:-1]
            )

            standalone_question = rewrite_question(
                question,
                previous_history
            )

            selected_source = select_source(
                standalone_question,
                previous_history
            )

            if selected_source == "document":

                retrieved_chunks = retrieve_relevant_chunks(
                    standalone_question,
                    st.session_state.documents
                )

                if retrieved_chunks:

                    answer = generate_answer(
                        standalone_question,
                        retrieved_chunks
                    )

                    sources = [
                        {
                            "document": st.session_state.uploaded_file_name,
                            "page": chunk["page"],
                            "text": chunk["text"]
                        }
                        for chunk in retrieved_chunks
                    ]

                else:

                    answer = (
                        "The uploaded document does not contain enough "
                        "relevant information."
                    )

            elif selected_source == "campaign":

                answer = answer_with_campaign_tools(
                    standalone_question,
                    campaign_df,
                    previous_history
                )

           
            
            elif selected_source == "both":

                retrieved_chunks = retrieve_relevant_chunks(
                    standalone_question,
                    st.session_state.documents
                )

                document_context = "\n".join(
                    chunk["text"]
                    for chunk in retrieved_chunks
                )

                campaign_answer = answer_with_campaign_tools(
                    standalone_question,
                    campaign_df,
                    previous_history
                )

                if retrieved_chunks:

                    answer = generate_combined_answer(
                        standalone_question,
                        document_context,
                        campaign_answer
                    )

                    sources = [
                        {
                            "document": st.session_state.uploaded_file_name,
                            "page": chunk["page"],
                            "text": chunk["text"]
                        }
                        for chunk in retrieved_chunks
                    ]

                else:

                    answer = (
                        campaign_answer
                        + "\n\n**Document information:** "
                        "The uploaded PDF does not contain "
                        "enough relevant information to answer "
                        "the document-related part."
                    )

            else:

                answer = (
                    "I couldn't determine which data source to use. "
                    "Please rephrase your question."
                )

        # =====================================
        # ONLY CSV UPLOADED
        # =====================================

        elif csv_ready:

            answer = answer_campaign_question(
                question,
                campaign_context,
                st.session_state.chat_history[:-1]
            )

        # =====================================
        # ONLY PDF UPLOADED
        # =====================================

        elif pdf_ready:

            previous_history = (
                st.session_state.chat_history[:-1]
            )

            standalone_question = rewrite_question(
                question,
                previous_history
            )

            retrieved_chunks = retrieve_relevant_chunks(
                standalone_question,
                st.session_state.documents
            )

            if retrieved_chunks:

                answer = generate_answer(
                    standalone_question,
                    retrieved_chunks
                )

                sources = [
                    {
                        "document": st.session_state.uploaded_file_name,
                        "page": chunk["page"],
                        "text": chunk["text"]
                    }
                    for chunk in retrieved_chunks
                ]

            else:

                answer = (
                    "The uploaded document does not contain enough "
                    "relevant information to answer this question."
                )

        # =====================================
        # NO VALID FILE UPLOADED
        # =====================================

        else:

            answer = (
                "Please upload a successfully processed "
                "AdTech PDF or Campaign CSV first."
            )

        # =====================================
        # SAVE ASSISTANT RESPONSE
        # =====================================

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer,
            "sources": sources
        })

        st.rerun()

    except Exception as e:

        st.error(
            f"Something went wrong while generating your answer: {e}"
        )
