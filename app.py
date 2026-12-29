
import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=api_key)
#TO store chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

st.title("AdTech AI Copilot")
st.write("Your AI-powered advertising assistant.")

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
            
            response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=st.session_state.chat_history,
            config={
                "system_instruction": """
                You are an AI assistant for advertising technology teams.
        
                Your responsibilities:
                1. Explain AdTech and programmatic advertising concepts.
                2. Explain metrics such as CPM, CPC, CTR and ROAS.
                3. Help users understand advertising technology.
                4. Give clear and beginner-friendly explanations.
                5. Never invent campaign statistics or claim access to data
                    that has not been provided.
                6. If you don't know an answer, clearly say so.
                """
    }
)

            with st.chat_message("model"):
             st.write(response.text)
            st.session_state.chat_history.append({
            "role": "model",
            "parts": [{"text": response.text}]
        })

    except Exception as e:
           st.error(f"Something went wrong: {e}")
    
