from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView


@method_decorator(login_required, name='dispatch')
class DashboardHomeView(TemplateView):
    """
    Main dashboard view for authenticated users.
    """
    template_name = 'dashboard/home.html'

    def get_context_data(self, **kwargs):
        """Add additional context data to the template."""
        context = super().get_context_data(**kwargs)

        user = self.request.user

        # Add user and profile information
        context.update({
            'user': user,
            'profile': user.profile,
            'full_name': user.get_full_name(),
            'short_name': user.get_short_name(),
        })

        return context


@login_required
def dashboard_home(request):
    """
    Function-based view for the dashboard home page.
    Alternative implementation to the class-based view above.
    """
    context = {
        'user': request.user,
        'profile': request.user.profile,
        'full_name': request.user.get_full_name(),
        'short_name': request.user.get_short_name(),
    }

    return render(request, 'dashboard/home.html', context)