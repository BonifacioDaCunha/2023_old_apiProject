"""Explication
    Here we are creating a vector Data Base from a local dataset that contais some relevant informations about the Politecnic institute of UJES, Huambo, using chomaDB  to vectorize all informations

from langchain_community.document_loaders import PyPDFLoader, CSVLoader
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings
from langchain_text_splitters import CharacterTextSplitter


#loader = PyPDFLoader("./docsDB/testeONe.pdf")
loader = CSVLoader("./docsDB/quiz.csv")
documents = loader.load()

text_splitter = CharacterTextSplitter(chunk_size = 1000, chunk_overlap = 0) #  divide the dataset into small parts
texts = text_splitter.split_documents(documents)

embeddings = OllamaEmbeddings() # transforms all small parts into vectore

chroma_dist = "./chroma_db/" # where the vectores will be stored

vectorstore = Chroma.from_documents(texts, embeddings, persist_directory=chroma_dist) # store the vectores into CHromaDb

"""

from langchain import hub
from langchain_community.document_loaders import PyPDFLoader
from langchain_chroma import Chroma
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_community.embeddings import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.llms.ollama import Ollama

llm = Ollama(model = "gemma:2b", temperature = 0) 

#Carregando um dataset local em PDF

loader = PyPDFLoader("./docsDB/ip_info.pdf")
documents = loader.load()

#Criando o divisor de texto em pequenos blocos de tamanho 1000 caracteres
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1024,
    chunk_overlap=0,
    separators=" \n"

)

#Fazendo a divisão do dataset em pequenos blocos, e armazenando-os no banco de dados
split = text_splitter.split_documents(documents)
vectorstore = Chroma.from_documents(
    documents= split,
    embedding=OllamaEmbeddings(),
    persist_directory="./chroma_db"
    )

