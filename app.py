
import streamlit as st
from retrieval import create_retriever, get_answer

st.set_page_config(
    page_title="Invest Telangana RAG Assistant",
    page_icon="🏢",
    layout="centered"
)

st.title("Invest Telangana Global Summit 2026")
st.subheader("Hybrid RAG Assistant")

st.write(
    "Ask questions about investments, sectors, policies "
    "and partnerships from the summit report."
)


@st.cache_resource
def load_retriever():
    return create_retriever()


try:
    retriever = load_retriever()

except Exception as e:
    st.error(f"Unable to load knowledge base: {e}")
    st.stop()


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


# User input
question = st.chat_input("Ask your question here...")


if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner("Searching the report..."):

            try:
                result = get_answer(question, retriever)

                # Separate answer and sources
                if "\n\nSources: " in result:
                    answer, sources = result.rsplit(
                        "\n\nSources: ", 1
                    )
                else:
                    answer = result
                    sources = "Not available"

                st.write(answer)

                with st.expander("View source pages"):
                    st.write(sources)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Unable to generate answer: {e}")
