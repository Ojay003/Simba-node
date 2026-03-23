# webhooks/models.py
from django.db import models

class SecurityAlert(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=100)
    pr_url = models.URLField()
    action = models.CharField(max_length=50)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.action} - {self.title}"