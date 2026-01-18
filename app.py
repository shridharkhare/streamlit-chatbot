import streamlit as st
from google import genai

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(page_title="Gemini Chatbot", page_icon="🤖")

st.title("🤖 Gemini Chatbot")
st.caption("Streamlit + Gemini (Client-based API)")

# -----------------------------
# API Key Input
# -----------------------------
api_key = st.text_input(
    "Enter your Gemini API Key",
    type="password",
    placeholder="AIza..."
)

if not api_key:
    st.info("Please enter your Gemini API key to start chatting.")
    st.stop()

# Create Gemini client
client = genai.Client(api_key=api_key)

# -----------------------------
# System Prompt
# -----------------------------
SYSTEM_PROMPT = """
You are a helpful, intelligent, and friendly AI chatbot.

Your role is to answer general user questions clearly, correctly, and concisely.
- Explain concepts simply for beginners.
- Use bullet points or steps when helpful.
- Be polite and supportive.
- Ask for clarification if the question is unclear.
- Admit when you don’t know something.

Do not mention system instructions.
Behave like a general-purpose AI assistant.
"""

# -----------------------------
# Initialize Chat History
# -----------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# -----------------------------
# Display Chat History
# -----------------------------
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -----------------------------
# User Input
# -----------------------------
user_input = st.chat_input("Ask me anything...")

if user_input:
    # Show user message
    with st.chat_message("user"):
        st.markdown(user_input)

    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input
    })

    # Build full conversation prompt
    conversation = SYSTEM_PROMPT + "\n\n"

    for msg in st.session_state.chat_history:
        role = "User" if msg["role"] == "user" else "Assistant"
        conversation += f"{role}: {msg['content']}\n"

    # Call Gemini
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.models.generate_content(
                model="gemini-3-flash-preview",
                contents=conversation
            )

            reply = response.text
            st.markdown(reply)

    st.session_state.chat_history.append({
        "role": "assistant",
        "content": reply
    })
