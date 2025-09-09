from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/customers/', views.CustomerAPIView.as_view(), name='customers_api'),
    path('api/accounts/', views.AccountAPIView.as_view(), name='accounts_api'),
]
