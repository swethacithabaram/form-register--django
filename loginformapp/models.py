from django.db import models

# Create your models here.
class register_form(models.Model):
    username=models.CharField(max_length=50)
    email=models.EmailField()
    password=models.IntegerField()
   



