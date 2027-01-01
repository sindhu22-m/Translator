from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class Translation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    original_text = models.TextField()
    translated_text = models.TextField()
    language = models.CharField(max_length=30)
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.original_text[:30]} → {self.language}"