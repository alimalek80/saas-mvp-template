from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView
from .forms import (
    CustomUserCreationForm, 
    CustomAuthenticationForm,
    ProfileUpdateForm,
    UserUpdateForm
)


class CustomLoginView(LoginView):
    """
    Custom login view using email authentication.
    """
    form_class = CustomAuthenticationForm
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        """Redirect to dashboard after successful login."""
        return reverse_lazy('dashboard:home')


def logout_view(request):
    """
    Custom logout view that handles both GET and POST requests.
    GET: Show logout confirmation page
    POST: Actually log out the user
    """
    if request.method == 'POST':
        # Handle actual logout
        logout(request)
        messages.info(request, 'You have been successfully logged out.')
        return render(request, 'accounts/logout.html')
    else:
        # Show logout confirmation page for GET requests
        return render(request, 'accounts/logout_confirm.html')


class SignUpView(CreateView):
    """
    User registration view.
    """
    form_class = CustomUserCreationForm
    template_name = 'accounts/signup.html'
    success_url = reverse_lazy('dashboard:home')

    def form_valid(self, form):
        """Save the user and log them in automatically."""
        response = super().form_valid(form)

        # Log the user in after successful registration
        login(self.request, self.object)

        messages.success(
            self.request, 
            f'Welcome to our platform, {self.object.get_short_name()}!'
        )

        return response


@login_required
def profile_edit(request):
    """
    View for editing user profile information.
    """
    if request.method == 'POST':
        # Handle form submission
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(
            request.POST, 
            instance=request.user.profile
        )

        if user_form.is_valid() and profile_form.is_valid():
            # Save both forms
            user_form.save()
            profile_form.save()

            messages.success(request, 'Your profile has been updated successfully!')
            return redirect('accounts:profile_edit')
        else:
            messages.error(request, 'Please correct the errors below.')

    else:
        # Display the forms
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=request.user.profile)

    context = {
        'user_form': user_form,
        'profile_form': profile_form,
    }

    return render(request, 'accounts/profile_edit.html', context)