import setup.settings
from store.models import Category
from setup import settings

#variaveis que serão usadas pelos templates se não forem fornecidas pela view. Podemos colocar algo pros artigos tambem usarem aqui
def ecomstore(request):
    return{
        'active_categories':Category.objects.filter(is_active=True),
        'site_name':settings.SITE_NAME,
        'meta_keywords':settings.META_KEYWORDS,
        'meta_description':settings.META_DESCRIPTION,
        'request':request

    }

