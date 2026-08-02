import streamlit as st

from components.cards import executive_hero
from components.filters import get_active_filters, render_filters
from services.api_client import ask_ai


def show_ai_chat():
    executive_hero(
        "Decision intelligence",
        "AI Strategy Studio",
        "Interrogate the business using grounded evidence, cited sources, and the active organizational scope.",
    )
    render_filters()
    filters = get_active_filters()

    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []

    for message in st.session_state.chat_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message.get("sources"):
                with st.expander("Retrieved sources"):
                    for source in message["sources"]:
                        st.markdown(
                            f"**[{source['id']}] {source['title']}**  \n"
                            f"{source['content']}"
                        )

    if st.button("Clear conversation"):
        st.session_state.chat_messages = []
        st.rerun()

    question = st.chat_input("Which region needs attention, and why?")
    if not question:
        return

    st.session_state.chat_messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Retrieving evidence and generating an answer..."):
            response = ask_ai(question, **filters)
        if not response:
            return
        answer = response["data"]
        sources = response.get("sources", [])
        st.markdown(answer)
        if sources:
            with st.expander("Retrieved sources"):
                for source in sources:
                    st.markdown(
                        f"**[{source['id']}] {source['title']}**  \n"
                        f"{source['content']}"
                    )
    st.session_state.chat_messages.append(
        {"role": "assistant", "content": answer, "sources": sources}
    )