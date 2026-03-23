from django.urls import path
from . import views

urlpatterns = [
    path('login/',views.login_view, name='login'),
    path('index/',views.index_view, name='index'),
    path('register/',views.register1_view),
    path('verify-otp/',views.verify_otp, name='verify_otp'),
    path('resend-otp/',views.resend_otp),
    path('logout/',views.logout_view),
    path('register-form/', views.register_form),
]
