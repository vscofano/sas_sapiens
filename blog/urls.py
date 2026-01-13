from django.urls import path
from .views import BlogListView,ArticleCategoryDetailView,BlogDetailView


urlpatterns = [
    path('',BlogListView.as_view(),name='blog_index'),
    path('article-category/<slug:slug>',ArticleCategoryDetailView.as_view(),name='show_blog_category'),
    path('post/<slug:slug>/',BlogDetailView.as_view(),name='post_detail'),
]