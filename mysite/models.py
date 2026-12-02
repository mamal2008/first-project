from django.db import models

class student(models.Model):
    name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)
    resume=models.TextField(null=True)
    phone_number=models.DecimalField(null=True)
    def __str__(self):
        return self.name
    