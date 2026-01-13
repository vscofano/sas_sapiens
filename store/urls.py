from django.urls import path
from .views import ProductDetailView,CatagorydetailView,CatagoryListView,CartView,AddToCartView,CheckOutView

urlpatterns = [
    path('home',CatagoryListView.as_view(),name='index_store'), 
    path('category/<slug:slug>',CatagorydetailView.as_view(),name='show_category'),  
    path('product/<slug:slug>',ProductDetailView.as_view(),name='show_product'),
    path('add-to-cart/',AddToCartView.as_view(),name='add_to_cart'),
    path('cart/',CartView.as_view(),name='cart'),
    path('checkout/',CheckOutView.as_view(),name='chekout'),    
]