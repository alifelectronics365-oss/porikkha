from django.urls import path
from vai import views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path("verify-otp/<int:account_id>/", views.verify_otp_view, name="verify_otp"),
]
