from django.shortcuts import render
from django.utils.safestring import mark_safe
from django.template import Template, Context
from django.views import generic
from .models import Article,ArticleCategory
from utils.views import ContextDataSEO


class ArticleCategoryDetailView(generic.DetailView):
    model = ArticleCategory
    template_name = 'article_category.html'
    context_object_name = 'aticle_category'


class BlogListView(generic.ListView):
    model = Article
    template_name = 'home_blog.html'
    context_object_name = 'list_article'

class BlogDetailView(generic.DetailView):
    model = Article
    template_name = 'post_detail.html'
    context_object_name = 'article'

    #Exibição do HTML inserido no banco de dados
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        article = context['article']
        data_context = {
            "post": article,
        }
        template = Template(article.html_artigo)
        article.html_artigo = mark_safe(template.render(Context(data_context)))
        return context



