from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings
from django.contrib.auth.models import User

class User(AbstractUser):
    USER_TYPE_CHOICES = [
        ('freelancer', 'Freelancer'),
        ('recruiter', 'Recruiter'),
    ]
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES)
    email = models.EmailField(unique=True)
    mobile_number = models.CharField(max_length=10, null=True, blank=True)

class Skill(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class TechStack(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class FreelancerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='freelancer_profile')
    education = models.CharField(max_length=200, blank=True, default='')
    experience = models.TextField(blank=True, default='')
    skills = models.ManyToManyField(Skill, blank=True)
    tech_stack = models.ManyToManyField(TechStack, blank=True)
    bio = models.TextField(blank=True, default='')

    def __str__(self):
        return self.user.username
        
class RecruiterProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=200, blank=True, default='')
    company_website = models.CharField(max_length=200, blank=True, default='')
    about_company = models.TextField(blank=True, default='')
