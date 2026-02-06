import streamlit as st

from memory_config import SimpleConversationMemory
from main import build_answer


# Initialize memory in Streamlit session state
if "memory" not in st.session_state:
    st.session_state.memory = SimpleConversationMemory()

if "messages" not in st.session_state:
    # Store messages as {"role": "user"/"bot", "content": "..."}
    st.session_state.messages = []

st.set_page_config(page_title="Knowledge Bot", page_icon="💬")

st.title("Conversational Knowledge Bot (Offline + Wikipedia)")
st.write("Ask factual questions and follow up with context-aware questions like *Where did he study?*")


# Display chat history
for msg in st.session_state.messages:
    with st.chat_message("user" if msg["role"] == "user" else "assistant"):
        st.markdown(msg["content"])


# Chat input
user_input = st.chat_input("Type your question here...")
if user_input:
    # Add user message to UI + memory
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.session_state.memory.add_user_message(user_input)

    # Generate answer
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = build_answer(user_input, st.session_state.memory)
            st.markdown(answer)

    # Add bot message to UI + memory
    st.session_state.messages.append({"role": "bot", "content": answer})
    st.session_state.memory.add_bot_message(answer)
