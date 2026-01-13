from django.shortcuts import render


class ContextDataSEO():
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = self.name 
        context['meta_keywords'] = self.meta_keywords
        context['meta_description'] = self.meta_description
        return context
    


