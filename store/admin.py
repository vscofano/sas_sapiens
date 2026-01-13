from django.contrib import admin
from.models import Product,IscaDigital,Category
from.forms import ProductAdminForm

#criar o mesmo para o modelos de artigos
class ProductAdmin(admin.ModelAdmin): 
    form = ProductAdminForm

    list_display = ('name','price','old_price','created_at','update_at',)
    list_display_links = ('name',)#hiper link que leva a uma pagina de edição
    list_per_page = 50
    ordering = ['-created_at']
    search_fields = ['name','description','meta_keywords','meta_description']#pode ser adicionado campos confirme precisao
    exclude = ('created_at','update_at',)
    prepopulated_fields = {'slug':('name',)} #faz preencher automaticamente

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name','created_at','update_at',)
    list_display_links = ('name',)
    list_per_page = 20
    ordering = ['name']
    search_fields = ['name','description','meta_keywords','meta_description']
    exclude = ('created_at','updated_at',)
    prepopulated_fields = {'slug':('name',)}#faz o campo slug ser preenchido automaticamente com o nome


admin.site.register(Category, CategoryAdmin)
admin.site.register(Product, ProductAdmin)
admin.site.register(IscaDigital)