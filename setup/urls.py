from django.contrib import admin
from django.urls import path,include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')), 
    path('accounts/', include('allauth.urls')), 
    path('blog/',include('blog.urls')),
    path('marketing/',include('marketing.urls')),
    path('store/',include('store.urls')),
    path('checkout/',include('checkout.urls')),

]
hendler404 = 'setup.views.file_not_found_404'
