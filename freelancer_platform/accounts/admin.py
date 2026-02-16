from django.contrib import admin
from .models import Skill,TechStack,User, FreelancerProfile

admin.site.register(User)
admin.site.register(Skill)
admin.site.register(TechStack)
admin.site.register(FreelancerProfile)
