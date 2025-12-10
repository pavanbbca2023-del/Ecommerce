from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .models import UserProfile, Address


@require_http_methods(["GET", "POST"])
def register(request):
    """User registration view"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        
        # Validation
        if password1 != password2:
            messages.error(request, 'Passwords do not match')
            return redirect('account:register')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('account:register')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('account:register')
        
        # Create user
        user = User.objects.create_user(username=username, email=email, password=password1)
        UserProfile.objects.create(user=user)
        
        messages.success(request, 'Account created successfully! Please login.')
        return redirect('account:login')
    
    return render(request, 'account/register.html')


@require_http_methods(["GET", "POST"])
def login_view(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('account:profile')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            next_url = request.GET.get('next', 'account:profile')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password')
    
    return render(request, 'account/login.html')


@login_required(login_url='account:login')
def logout_view(request):
    """User logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully!')
    return redirect('home:home')


@login_required(login_url='account:login')
def profile(request):
    """User profile view"""
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    addresses = request.user.addresses.all()
    
    context = {
        'profile': profile,
        'addresses': addresses,
    }
    return render(request, 'account/profile.html', context)


@login_required(login_url='account:login')
@require_http_methods(["GET", "POST"])
def edit_profile(request):
    """Edit user profile"""
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        request.user.first_name = request.POST.get('first_name', '')
        request.user.last_name = request.POST.get('last_name', '')
        request.user.email = request.POST.get('email', '')
        request.user.save()
        
        profile.phone = request.POST.get('phone', '')
        profile.address = request.POST.get('address', '')
        profile.city = request.POST.get('city', '')
        profile.state = request.POST.get('state', '')
        profile.postal_code = request.POST.get('postal_code', '')
        profile.country = request.POST.get('country', '')
        profile.gender = request.POST.get('gender', '')
        profile.save()
        
        messages.success(request, 'Profile updated successfully!')
        return redirect('account:profile')
    
    context = {'profile': profile}
    return render(request, 'account/edit_profile.html', context)


@login_required(login_url='account:login')
def address_list(request):
    """List all user addresses"""
    addresses = request.user.addresses.all()
    context = {'addresses': addresses}
    return render(request, 'account/address_list.html', context)


@login_required(login_url='account:login')
@require_http_methods(["GET", "POST"])
def add_address(request):
    """Add new address"""
    if request.method == 'POST':
        address = Address(user=request.user)
        address.address_type = request.POST.get('address_type')
        address.full_name = request.POST.get('full_name')
        address.phone = request.POST.get('phone')
        address.address_line_1 = request.POST.get('address_line_1')
        address.address_line_2 = request.POST.get('address_line_2', '')
        address.city = request.POST.get('city')
        address.state = request.POST.get('state')
        address.postal_code = request.POST.get('postal_code')
        address.country = request.POST.get('country')
        address.is_default = request.POST.get('is_default') == 'on'
        address.save()
        
        messages.success(request, 'Address added successfully!')
        return redirect('account:address_list')
    
    return render(request, 'account/add_address.html')


@login_required(login_url='account:login')
@require_http_methods(["GET", "POST"])
def edit_address(request, id):
    """Edit address"""
    address = get_object_or_404(Address, id=id, user=request.user)
    
    if request.method == 'POST':
        address.address_type = request.POST.get('address_type')
        address.full_name = request.POST.get('full_name')
        address.phone = request.POST.get('phone')
        address.address_line_1 = request.POST.get('address_line_1')
        address.address_line_2 = request.POST.get('address_line_2', '')
        address.city = request.POST.get('city')
        address.state = request.POST.get('state')
        address.postal_code = request.POST.get('postal_code')
        address.country = request.POST.get('country')
        address.is_default = request.POST.get('is_default') == 'on'
        address.save()
        
        messages.success(request, 'Address updated successfully!')
        return redirect('account:address_list')
    
    context = {'address': address}
    return render(request, 'account/edit_address.html', context)


@login_required(login_url='account:login')
def delete_address(request, id):
    """Delete address"""
    address = get_object_or_404(Address, id=id, user=request.user)
    address.delete()
    messages.success(request, 'Address deleted successfully!')
    return redirect('account:address_list')
