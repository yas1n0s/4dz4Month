from django.db import models

class Info(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()