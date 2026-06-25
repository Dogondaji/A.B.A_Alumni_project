from django.shortcuts import render, redirect
from .models import Classmate

def home(request):
    # Hardcoded credentials
    REQUIRED_USERNAME = "ABACLASSOF2024"
    REQUIRED_PASSWORD = "@ABA2024"

    if request.method == "POST":
        entered_username = request.POST.get("username")
        entered_password = request.POST.get("password")

        if entered_username == REQUIRED_USERNAME and entered_password == REQUIRED_PASSWORD:
            # Grant access if credentials match
            request.session['is_authenticated'] = True
            return redirect('home')
        else:
            # Show error if credentials are wrong
            return render(request, 'login.html', {'error': 'Invalid Username or Password!'})

    # Check if user is already authenticated
    if not request.session.get('is_authenticated'):
        return render(request, 'login.html')

    # Display gallery if authenticated
    students = Classmate.objects.all().order_by('-date_joined')
    return render(request, 'index.html', {'students': students})