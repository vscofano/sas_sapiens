from django.contrib import admin
from .models import ArticleCategory,Article

class CategoryArticleAdmin(admin.ModelAdmin):
    list_display = ('name','created_at','update_at')
    list_display_links = ('name',)
    list_per_page = 20
    ordering = ['name']
    search_fields = ['title','description','meta_keywords','meta_description']
    exclude = ('created_at','update_at')
    prepopulated_fields = {'slug':('name',)}


class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title','position_funnel','created_at','update_at')
    list_display_links = ('title',)
    list_per_page = 50
    ordering = ['position_funnel']
    search_fields = ['title','meta_keywords','meta_description']
    exclude = ('created_at','update_at')
    prepopulated_fields = {'slug':('title',)}
    


admin.site.register(ArticleCategory,CategoryArticleAdmin)
admin.site.register(Article,ArticleAdmin)