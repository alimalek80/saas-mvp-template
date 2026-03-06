from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView


@method_decorator(login_required, name='dispatch')
class ProjectsHomeView(TemplateView):
    """
    Projects home page - placeholder view.
    """
    template_name = 'projects/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            'page_title': 'Projects',
            'module_name': 'projects'
        })
        return context
