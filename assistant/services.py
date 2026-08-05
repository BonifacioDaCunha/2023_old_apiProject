from .models import ChatHistory

class ChatHistoryService:
    def __init__(self, session_id):
        self.session_id = session_id
        

    def add_user_message(self, message):
        ChatHistory.objects.create(session_id=self.session_id, message=message, is_user=True)
    
    def add_assistant_message(self, message):
        ChatHistory.objects.create(session_id=self.session_id, message=message, is_user=False)
        
    def get_chat_history(self):
        chat_history = ChatHistory.objects.filter(session_id=self.session_id).order_by('timestamp')
        return [
            {"message": item.message, "is_user": item.is_user, "timestamp": item.timestamp.isoformat()}
            for item in chat_history   
        ]