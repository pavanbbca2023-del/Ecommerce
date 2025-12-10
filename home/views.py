from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from .models import Product, Category
from .models import Order, Payment
from django.urls import reverse
from django.shortcuts import redirect
from decimal import Decimal
from django.contrib.auth.decorators import login_required


def home(request):
    """Home page view showing featured products"""
    products = Product.objects.filter(is_active=True)[:8]
    categories = Category.objects.all()
    context = {
        'products': products,
        'categories': categories,
    }
    return render(request, 'home/home.html', context)


def product_list(request):
    """Display all active products with filtering"""
    products = Product.objects.filter(is_active=True)
    categories = Category.objects.all()
    
    # Filter by category if provided
    category_slug = request.GET.get('category')
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    
    context = {
        'products': products,
        'categories': categories,
        'selected_category': category_slug,
    }
    return render(request, 'home/product_list.html', context)


def product_detail(request, slug):
    """Display detailed product information"""
    product = get_object_or_404(Product, slug=slug, is_active=True)
    related_products = Product.objects.filter(
        category=product.category,
        is_active=True
    ).exclude(id=product.id)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'home/product_detail.html', context)


def category_list(request):
    """Display all categories"""
    categories = Category.objects.all()
    context = {'categories': categories}
    return render(request, 'home/category_list.html', context)


def add_to_cart(request, product_id):
    """Add product to session-based cart"""
    cart = request.session.get('cart', {})
    qty = int(request.POST.get('quantity', 1)) if request.method == 'POST' else 1
    cart[str(product_id)] = cart.get(str(product_id), 0) + qty
    request.session['cart'] = cart
    return redirect(request.META.get('HTTP_REFERER', reverse('home:product_list')))


def view_cart(request):
    """Show items in the session cart"""
    cart = request.session.get('cart', {})
    items = []
    total = Decimal('0.00')
    for pid, qty in cart.items():
        try:
            product = Product.objects.get(id=int(pid))
        except Product.DoesNotExist:
            continue
        subtotal = product.price * qty
        items.append({'product': product, 'qty': qty, 'subtotal': subtotal})
        total += subtotal

    context = {'items': items, 'total': total}
    return render(request, 'home/cart.html', context)


@login_required(login_url='account:login')
def checkout(request):
    """Checkout page — shows total and mock pay option"""
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('home:product_list')

    items = []
    total = Decimal('0.00')
    for pid, qty in cart.items():
        try:
            product = Product.objects.get(id=int(pid))
        except Product.DoesNotExist:
            continue
        subtotal = product.price * qty
        items.append({'product': product, 'qty': qty, 'subtotal': subtotal})
        total += subtotal

    if request.method == 'POST':
        # Create Order
        order = Order.objects.create(user=request.user, total=total, status='paid')
        # Create Payment record (mock)
        Payment.objects.create(order=order, amount=total, method='mock', transaction_id=f'MOCK-{order.id}')
        # Clear cart
        request.session['cart'] = {}
        return redirect('home:payment_success', order_id=order.id)

    context = {'items': items, 'total': total}
    return render(request, 'home/checkout.html', context)


@login_required(login_url='account:login')
def payment_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'home/payment_success.html', {'order': order})