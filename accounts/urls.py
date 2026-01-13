from django.urls import path
from .views import (
    CustomLoginView, SignUpView,
    CustomPasswordResetView, CustomPasswordResetDoneView,
    CustomPasswordResetConfirmView, CustomPasswordResetCompleteView,
    CustomPasswordChangeView, CustomPasswordChangeDoneView, UserEditView,UserProfileView,CustomLogoutView,custom_email_redirect_allauth,ChangeEmailView,ConfirmEmailChangeView
)

urlpatterns = [
    path('email/',custom_email_redirect_allauth,name='account_email'),
    path("login/", CustomLoginView.as_view(), name="login"),
    path("signup/", SignUpView.as_view(), name="signup"),
    path("my_profile/<int:pk>", UserProfileView.as_view(), name='my_profile'),
    path("my_profile/<int:pk>/edit", UserEditView.as_view(), name='edit_my_profile'),

    # Reset de senha
    path("password-reset/", CustomPasswordResetView.as_view(), name="password_reset"),
    path("password-reset/done/", CustomPasswordResetDoneView.as_view(), name="password_reset_done"),
    path("reset/<uidb64>/<token>/", CustomPasswordResetConfirmView.as_view(), name="password_reset_confirm"),
    path("reset/done/", CustomPasswordResetCompleteView.as_view(), name="password_reset_complete"),

    # Troca de senha
    path("password-change/", CustomPasswordChangeView.as_view(), name="password_change"),
    path("password-change/done/", CustomPasswordChangeDoneView.as_view(), name="password_change_done"),
    #logout
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    
    #email_confirm
    path('change-email/',ChangeEmailView.as_view(),name='change_email'),
    path('confirm-email/<uidb64>/<token>/<new_email>/',ConfirmEmailChangeView.as_view(),name='confirm_email_change'),
    
]