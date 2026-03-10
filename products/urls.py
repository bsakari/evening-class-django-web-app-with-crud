from django.urls import path
from . import views as product_views

urlpatterns = [
    path('', product_views.all_products, name='all-products-url'),
    path('create/', product_views.create_product, name='create-product-url'),
    path('update/<int:product_id>/', product_views.update_product, name='update-product-url'),
    path('pay/', product_views.pay_product, name='pay-product-url'),
    path('delete/<int:product_id>/', product_views.delete_product, name='delete-product-url'),
    path('pay/<int:product_id>', product_views.payment, name='product-payment-url'),
]