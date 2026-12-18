import streamlit as st

from faq_engine import FAQBot

st.set_page_config(page_title="FAQ Chatbot", page_icon="🤖")
st.title("🤖 FAQ Chatbot")
st.caption("Ask me about ShopEasy: orders, shipping, returns, payments and more.")


@st.cache_resource
def load_bot():
    return FAQBot("faqs.json")


bot = load_bot()

# Sidebar with example questions
with st.sidebar:
    st.header("Try asking")
    for item in bot.faqs[:8]:
        st.write("•", item["question"])
    if st.button("Clear chat"):
        st.session_state.pop("messages", None)
        st.rerun()

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! 👋 I'm the ShopEasy assistant. How can I help you today?"}
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_text = st.chat_input("Type your question here...")
if user_text:
    st.session_state.messages.append({"role": "user", "content": user_text})
    with st.chat_message("user"):
        st.markdown(user_text)

    answer, score, matched = bot.get_answer(user_text)
    reply = answer
    if matched:
        reply += f"\n\n*Matched FAQ: \"{matched}\" (similarity {score:.2f})*"

    with st.chat_message("assistant"):
        st.markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
