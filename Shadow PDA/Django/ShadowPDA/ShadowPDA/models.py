from django.db import models
from django.utils import timezone

class ChatHistory(models.Model):
    user_message = models.TextField()
    bot_response = models.TextField()
    timestamp = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user_message[:50]} - {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}"
