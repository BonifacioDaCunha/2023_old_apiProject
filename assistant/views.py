import json
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from langchain_community.llms.ollama import Ollama

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder, PromptTemplate



@api_view(['POST'])
@permission_classes([AllowAny])
def get_response(request):
   llm = Ollama(model= "phi3:mini", temperature=0 )
   chat_history = []
   
   #chat_history_list=(request.data["chat"])
   #chat_history = [(item['role'], item['content']) for item in chat_history_list] #Transformando em tuplas
	
   
   """
    prompt_template = ChatPromptTemplate.from_messages(
        messages=chat_history

    )
    """ 
  #prompt_template |
   chain = llm
   question = request.data["question"]

  
   response = chain.invoke(question)
   #print(chat_history)
   print(response)
   return Response({"answer" : response}, status=status.HTTP_200_OK)











































"""_summary_
  
def answer(query):
    response = llm.invoke(query)
    return response

    response = llm.invoke("o que é uma aula?")
response_strutured = {"answer": response}
print(response_strutured)
   
@api_view(['GET'])
@permission_classes([AllowAny])
def get_answer(request):
    question = request.data['question']
    response = llm.invoke(question)
    response_strutured = {"answer": response}
    return Response( response_strutured, status=status.HTTP_200_OK)
    
"""