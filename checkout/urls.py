from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('',views.TutorialCheckoutView.as_view(),name='checkout_page'),
    path('config/',views.stripe_config,name='checkout_config'),
    path('create-checkout-session/',views.create_checkout_session,name='checkout_session'),
    path('success/',views.SuccessView.as_view(),name='checkout_success'),
    path('cancelled/',views.CancelledView.as_view(),name='checkout_cancelled'),
    path('webhook/',views.stripe_webhook,name ='webhook'),
]