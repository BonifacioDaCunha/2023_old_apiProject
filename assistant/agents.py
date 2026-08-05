
from langchain_community.llms.ollama import Ollama
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_chroma import Chroma
from langchain_community.embeddings import OllamaEmbeddings
llm = Ollama(model= "gemma:2b")

embeddings= OllamaEmbeddings()
db = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)
retriever = db.as_retriever()



chat_history = []

prompt_template = ChatPromptTemplate.from_messages(
    [
        (
          "system",
          "Você é um assistente virtual chamado Ngunga e seu objectivo é ajudar os professores do Instituto Politécnico do Huambo na Elaboração de suas aulas. Deves responder de forma simples e educada."  
        ),
        MessagesPlaceholder(variable_name="chat_history", optional=True), 
        ("human", "{input}"),

    ]
)

chain = prompt_template |llm

def get_response(question, chat_history=[]):
    response = chain.invoke({"input": question, "chat_history": chat_history})
    print(response)
    return {"resposta" : response}
"""    
def start_app():
    while True:
        question = input("You: ")
        if question == "done":
            return
        
        response = get_response(question, chat_history)
        chat_history.append(HumanMessage(content=question))
        chat_history.append(AIMessage(content=response))       
        
        print("AI: " + response)

        
if __name__ == "__main__":
   get_response("Olá, quem é você?")
    
 """