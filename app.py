import streamlit as st
from chatbot import chatbot_chain

st.title("LangChain AI Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []


for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg["role"] == "user":
            st.write(msg["content"])
        else:
            res = msg["content"]
            st.write(f"**Category:** {res.category} | **Confidence:** {res.confidence}")
            st.markdown(res.answer.replace("\\n", "\n"))
            st.write(f"**Summary:** {res.summary}")
            st.write(f"**Keywords:** {', '.join(res.keywords)}")


user_input = st.chat_input("Ask a question...")

if user_input:

    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = chatbot_chain.invoke({"question": user_input})
            st.write(
                f"**Category:** {response.category} | **Confidence:** {response.confidence}"
            )
            st.markdown(response.answer.replace("\\n", "\n"))
            st.write(f"**Summary:** {response.summary}")
            st.write(f"**Keywords:** {', '.join(response.keywords)}")

    st.session_state.messages.append({"role": "assistant", "content": response})
