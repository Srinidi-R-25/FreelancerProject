from django.conf import settings
from django.db import models

class Job(models.Model):
    recruiter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    pay_per_hour = models.DecimalField(max_digits=10, decimal_places=2)
    experience_level = models.CharField(max_length=100)

    def __str__(self):
        return self.title
