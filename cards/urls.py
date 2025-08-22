from django.urls import path
from . import views

urlpatterns = [
    path('', views.card_list, name='shop'),   # Home = card list
    path('about/', views.about, name='about'),   # About page
    path('product/<int:id>/', views.product_detail, name='product_detail'),   # Product detail page 
]
