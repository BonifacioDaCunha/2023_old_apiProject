from django.urls import path
#from .virtual_assistant import assistant
from .views import get_response

urlpatterns = [
   # path('assistant/', assistant, name='assistant'),
    #path('get_answer/', get_answer, name='get_answer'),
    path("chat/", get_response),
]
