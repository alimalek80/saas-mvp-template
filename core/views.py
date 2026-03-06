from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required


def home(request):
    """
    Home page view. Redirects authenticated users to dashboard.
    """
    if request.user.is_authenticated:
        return redirect('dashboard:home')

    return render(request, 'core/home.html')