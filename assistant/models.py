from django.db import models

class ChatHistory(models.Model):
    session_id = models.CharField(max_length=100)
    message = models.TextField()
    is_user = models.BooleanField()
    timestamp = models.DateTimeField(auto_now_add=True)