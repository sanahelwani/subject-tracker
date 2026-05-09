from django.db import models
from django.contrib.auth.models import User
class Subject(models.Model):
    STATUS_CHOICES=[
        ('Past','Past'),
        ('Current','Current'),
        ('Future','Future'),
    ]
    name=models.CharField(max_length=200)
    status=models.CharField(max_length=10,choices=STATUS_CHOICES)
    grade=models.IntegerField(null=True,blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    def __str__(self):
        return self.name
    def passed(self):
        if self.grade is None:
            return False
        if self.grade>=60:
            return True