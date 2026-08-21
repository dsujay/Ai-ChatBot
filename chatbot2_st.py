import streamlit as st
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

# -------------------- LOAD API --------------------
load_dotenv()

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖"
)

st.title("AI CHATBOT 🤖")
st.caption("Powered by Llama 3.1 — ASK QUESTION HERE")

# -------------------- MODEL --------------------
llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)

# -------------------- CHAT HISTORY --------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        SystemMessage(content="You are a helpful AI assistant")
    ]

# -------------------- SIDEBAR: CHAT HISTORY LIST --------------------
with st.sidebar:
    st.header("🕘 Chat History")

    # Pull out just the user's questions to list in the sidebar
    user_questions = []

    for m in st.session_state.chat_history:

        if isinstance(m, HumanMessage):

          user_questions.append(m.content)

    if user_questions:
      i = 1

      for q in user_questions:
         if len(q) > 40:
          q = q[:40] + "..."

          st.write(str(i) + ". " + q)

          i = i + 1
    else:
        st.caption("No messages yet.")

    st.divider()

    if st.button("🗑️ Clear Chat"):
        st.session_state.chat_history = [
            SystemMessage(content="You are a helpful AI assistant")
        ]
        st.rerun()

# -------------------- SHOW OLD CHATS (main panel) --------------------
for message in st.session_state.chat_history:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.write(message.content)
    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.write(message.content)

# -------------------- INPUT BOX --------------------
user_prompt = st.chat_input("Type your message...")

# -------------------- WHEN USER SENDS MESSAGE --------------------
if user_prompt:
    # Save + show user message immediately, so it survives even if the API call fails
    st.session_state.chat_history.append(HumanMessage(content=user_prompt))
    with st.chat_message("user"):
        st.write(user_prompt)

    # Get AI response — wrapped so a failed API call doesn't crash the app
    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):
                result = model.invoke(st.session_state.chat_history)
            st.write(result.content)
            st.session_state.chat_history.append(AIMessage(content=result.content))
        except Exception as e:
            st.error(f"Error getting response: {e}")

    # Rerun so the new question appears in the sidebar list immediately
    st.rerun()