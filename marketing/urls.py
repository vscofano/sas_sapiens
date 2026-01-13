from django.urls import path
from .views import ObrigadoLeadQuizzTemplateView,FunilListView,DetailFunnel,TesteListView,TesteDetailView,FormularioView


urlpatterns = [
path('form-test/<slug:sellfunnel_slug>/<slug:testeperfil_slug>/', FormularioView.as_view(), name='pagina_captura'),
    path('thanks',ObrigadoLeadQuizzTemplateView.as_view(),name='pagina_obrigado'),   
    path('list-funnels',FunilListView.as_view(),name='index_funil'), 
    path('funnel-detail/<slug:slug>',DetailFunnel.as_view(),name='funnel_detail'), 
    path('test-list',TesteListView.as_view(),name='test_list'), 
    path('test-detail/<slug:slug>',TesteDetailView.as_view(),name='test_detail'), 
]