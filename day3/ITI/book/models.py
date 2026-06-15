from django.db import models

# Create your models here.
class Book(models.Model):
    title = models.CharField(default="default name", max_length=30)
    desc = models.CharField(default="default description", max_length=200)
    rate = models.IntegerField()
    def __str__(self):
        return f"{self.title} - ({self.rate})"
    
