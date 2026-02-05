import streamlit as st
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_classic.chains import RetrievalQA

load_dotenv()

st.set_page_config(page_title="Benni IT Support AI", page_icon="🤖")
st.title("🤖 Benni IT Support Assistant")
st.markdown("Ask me anything about company IT procedures or hardware setup.")

@st.cache_resource
def load_db():
    embeddings = OpenAIEmbeddings()
    return Chroma(persist_directory="./chroma_db", embedding_function=embeddings)

db = load_db()

llm = ChatOpenAI(model="gpt-4o", temperature=0)

qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=db.as_retriever()
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("How can I help you today?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        response = qa_chain.invoke({"query": prompt})
        answer = response["result"]
        st.markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})
