from django.urls import path
from .views import *




urlpatterns = [
    path('categories/', category_list, name='category-list'),
    path('categories/create/', create_category, name='category-create'),
    path('categories/update/<int:id>/', update_category, name='category-update'),
    path('categories/delete/<int:id>/', delete_category, name='category-delete'),
    path('products/', product_list, name='product-list'),
    path('products/create/', create_product, name='product-create'),
    path('products/update/<int:id>/', update_product, name='product-update'),
    path('products/delete/<int:id>/', delete_product, name='product-delete'),
    path('login/', login, name='login'),
    path('logout/', logout, name='logout'),
    path("signup/", signup, name="signup"),
    path("verify-email/<uidb64>/<token>/", verify_email, name="verify-email"),
]    




