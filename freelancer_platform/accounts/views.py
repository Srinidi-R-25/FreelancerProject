from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.conf import settings

from .models import User, FreelancerProfile,Skill,TechStack


def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email'] 
        mobile = request.POST['mobile']         
        password = request.POST['password']
        user_type = request.POST.get('user_type')

        if User.objects.filter(username=username).exists():
            return render(request, 'accounts/register.html', {'error': 'Username already exists'})

        if User.objects.filter(email=email).exists():
            return render(request, 'accounts/register.html', {'error': 'Email already exists'})

        user = User.objects.create_user(username=username,email=email,password=password, user_type=user_type,mobile_number=mobile)

        # Create freelancer profile only if user is freelancer
        if user_type == 'freelancer':
            FreelancerProfile.objects.create(user=user)

        return redirect('choose_login')

    return render(request, 'accounts/register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            if user.user_type == 'freelancer':
                return redirect('freelancer_dashboard')
            elif user.user_type == 'recruiter':
                return redirect('recruiter_dashboard')

        else:
            return render(request, 'accounts/login.html', {'error': 'Invalid credentials'})

    return render(request, 'accounts/login.html')


@login_required
def profile_view(request):
    if request.user.user_type != 'freelancer':
        return redirect('recruiter_dashboard')  # prevent recruiters

    try:
        profile = request.user.freelancer_profile
    except FreelancerProfile.DoesNotExist:
        profile = FreelancerProfile.objects.create(user=request.user)

    if request.method == 'POST':
        profile.education = request.POST.get('education')
        profile.experience = request.POST.get('experience')
        profile.bio = request.POST.get('bio')
        profile.save()

        skills_ids = request.POST.getlist('skills')
        tech_ids = request.POST.getlist('tech_stack')

        profile.skills.set(skills_ids)
        profile.tech_stack.set(tech_ids)

        messages.success(request, "Profile updated successfully!")
        return redirect('profile')

    skills = Skill.objects.all()
    tech_stack = TechStack.objects.all()

    return render(request, 'accounts/profile.html', {
        'profile': profile,
        'skills': skills,
        'tech_stack': tech_stack
    })


def logout_view(request):
    logout(request)
    return redirect('home')


def recruiter_login(request):
    return login_view(request)


def freelancer_login(request):
    return login_view(request)


def home(request):
    return render(request, 'home.html')


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

def freelancer_dashboard(request):
    return render(request, 'freelancer/dashboard.html')

def recruiter_dashboard(request):
    return render(request, 'accounts/recruiter_dashboard.html')
