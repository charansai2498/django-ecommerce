from django.shortcuts import render,get_object_or_404,redirect
from .models import Product
from cart.models import CartItem
from django.contrib.auth.decorators import login_required

# Create your views here.
def product_list(request):
    products=Product.objects.all()
    print("Products from DB:", products)
    return render(request,'store/product_list.html',{'products':products})
@login_required
def add_to_cart(request,product_id):
    product=get_object_or_404(Product,id=product_id)
    cart_item,created=CartItem.objects.get_or_create(
        user=request.user,
        product=product,
        defaults={'quantity':1}

    )
    if not created:
        cart_item.quantity +=1
        cart_item.save()
    return redirect('cart_detail')