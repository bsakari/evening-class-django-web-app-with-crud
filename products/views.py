from django.shortcuts import render, redirect
from .models import Product
from django.contrib import messages
from .mpesa.core import MpesaClient
from django.contrib.auth.decorators import login_required

client = MpesaClient()
stk_push_callback_url = "https://api.darajambili.com/express-payment"
b2c_callback_url = "https://api.darajambili.com/b2c/result"

@login_required
def all_products(request):
    products = Product.objects.all()
    context = {
        'products': products
    }
    return render(request, 'products/all-products.html', context)

@login_required
def create_product(request):
    if request.method == 'POST':
        name = request.POST.get('p-name')
        quantity = request.POST.get('p-quantity')
        size = request.POST.get('p-size')
        price = request.POST.get('p-price')

        Product.objects.create(
            name=name,
            quantity=quantity,
            size=size,
            price=price
        )

        messages.success(request, 'Product added successfully!')
        return redirect('create-product-url')
    return render(request, 'products/create.html')

@login_required
def update_product(request, product_id):
    # This is how to fetch an item (product) from the database
    product = Product.objects.get(id=product_id)
    # Prepare the fetched product into a context that the user can edit from the UI
    context = {'product': product}
    
    if request.method == "POST":
        updated_name = request.POST.get('p-name')
        updated_quantity = request.POST.get('p-quantity')
        updated_size = request.POST.get('p-size')
        updated_price = request.POST.get('p-price')
        
        # Proceed to update the DB data with the received data
        product.name = updated_name
        product.quantity = updated_quantity
        product.size = updated_size
        product.price = updated_price
        
        # Send the data back to the database
        product.save()
        
        # Go back to the products page with a success message
        messages.success(request, 'Product updated successfully')
        return redirect('all-products-url')
    
    return render(request, 'products/edit.html', context)

def pay_product(request):
    return render(request, 'products/pay.html')

@login_required
def delete_product(request, product_id):
    product = Product.objects.get(id=product_id)
    product.delete()
    messages.success(request, 'Product deleted successfully!')
    return redirect('all-products-url')

@login_required
def payment(request,product_id):
    product = Product.objects.get(id=product_id)
    context = {'product':product}
    if request.method == "POST":
        amount = request.POST.get('p-price')    
        phone_number = request.POST.get('phone-number')
        int_amount = int(amount)
        account_ref = "PAYMENT_001"
        transaction_desc = "Product payment"
        client.stk_push(phone_number, int_amount, account_ref, transaction_desc, stk_push_callback_url)
    return render(request, 'products/pay.html', context)
