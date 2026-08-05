from langchain_community.chat_message_histories import SQLChatMessageHistory
from langchain.chains.conversational_retrieval.base import ChatVectorDBChain
from langchain.prompts.chat import (
    ChatPromptTemplate,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
)
from .config import vectorstore, llm



system_message = "Você é um assistente virtual "
human_message = "{input}"
chat_prompt = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate(system_message),
    HumanMessagePromptTemplate(human_message),
])

def create_chat_chain():
    retriever = vectorstore.as_retriever()
    chat_chain = ChatVectorDBChain(
        retriever=retriever,
        qa_llm=llm,
        memory=SQLChatMessageHistory(session_id="default", connection_string="/db.sqlite3"),
        prompt=chat_prompt
    )
    return chat_chain

