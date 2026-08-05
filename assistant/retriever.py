from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.llms.ollama import Ollama
from langchain_chroma import Chroma
from langchain.prompts import ChatPromptTemplate


embeddings= OllamaEmbeddings()
PROMPT_TEMPLATE = """
responda a questão baseada no seguinte contexto:

{context}

----
responda a questão baseada no contexto acima: {question}

"""
db = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)
#retriever = db.as_retriever()


def query_rag(query_text: str):
    #db = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)
    results= db.similarity_search_with_score(query_text, k=5)
    context_text = "\n\n ---\n\n".join([doc.page_content for doc, _score in results])
    prompt_template= ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
    prompt = prompt_template.format(context = context_text, question =query_text)
    
    model = Ollama(model= "gemma:2b")
    response_text = model.invoke(prompt)
    
    sources = [doc.metadata.get("id", None) for doc, _socre in results]
    formatted_response = f"Response: {response_text}\n Sources: {sources}"
    print(formatted_response)
    return response_text


""" 
if __name__ == "__main__":
    
    query_rag("departamento de informática")
    
"""   
      
      
      
      