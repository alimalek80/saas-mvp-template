from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView


@method_decorator(login_required, name='dispatch')
class WorkspacesHomeView(TemplateView):
    """
    Workspaces home page - placeholder view.
    """
    template_name = 'workspaces/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            'page_title': 'Workspaces',
            'module_name': 'workspaces'
        })
        return context
