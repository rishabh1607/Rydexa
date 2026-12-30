from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.template import TemplateDoesNotExist, loader
from Rydexa_admin.models import Bike, Booking, Profile
from datetime import datetime
from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import validate_password
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
from Rydexa_admin.models import ContactMessage, FAQ, Review


def rental_cost(bike, days):
    day = bike.price_per_day
    week = bike.price_per_week or day * 7
    month = bike.price_per_month or day * 30
    months, rest = divmod(days, 30)
    weeks, extra = divmod(rest, 7)
    return months * month + min(weeks * week + min(extra * day, week), month)

def homepage(request):
    # Fetch premium bikes to display on the homepage
    premium_bikes = Bike.objects.filter(bike_type='premium')[:8]
    return render(request, 'index.html', {'premium_bikes': premium_bikes})


def about(request):
    return render(request, 'about_new.html')


def activities(request):
    return render(request, 'activities.html')


def contact(request):
    return render(request, 'contact.html')


def offers(request):
    return render(request, 'offers.html')


def pricing(request):
    # Fetch all bikes for the pricing catalog
    bikes = Bike.objects.all()
    # Also separate them for premium and standard sections
    premium_bikes = Bike.objects.filter(bike_type='premium')
    standard_bikes = Bike.objects.filter(bike_type='standard')
    scooties = Bike.objects.filter(bike_type='scooty')
    
    context = {
        'bikes': bikes,
        'premium_bikes': premium_bikes,
        'standard_bikes': standard_bikes,
        'scooties': scooties
    }
    return render(request, 'pricing.html', context)


def holidays(request):
    return render(request, 'holidays.html')


def travels(request):
    return render(request, 'travels.html')


def reviews(request):
    return render(request, 'reviews.html')


def blogs(request):
    return render(request, 'blogs.html')


def register(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('admin_dashboard')
        return redirect('dashboard')
        
    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        email = request.POST.get('email', '').strip().lower()
        mobile = request.POST.get('mobile')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        # Validation checks
        if not all([fullname, email, mobile, password, confirm_password]):
            messages.error(request, "Please fill in all the fields.")
            return render(request, 'register.html')
            
        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return render(request, 'register.html')
            
        if User.objects.filter(email__iexact=email).exists() or User.objects.filter(username__iexact=email).exists():
            messages.error(request, "Email address is already registered.")
            return render(request, 'register.html')
            
        if not (mobile.isdigit() and len(mobile) == 10):
            messages.error(request, "Enter a 10-digit mobile number.")
            return render(request, 'register.html')

        try:
            validate_password(password)
        except ValidationError as e:
            messages.error(request, " ".join(e.messages))
            return render(request, 'register.html')

        try:
            # Create user. Email acts as username.
            username = email
            # Split fullname into first and last name
            names = fullname.strip().split(' ', 1)
            first_name = names[0]
            last_name = names[1] if len(names) > 1 else ''
            
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name
            )
            
            # Create profile
            Profile.objects.create(user=user, mobile_number=mobile)
            
            # Authenticate and login the user
            authenticated_user = authenticate(request, username=username, password=password)
            if authenticated_user:
                auth_login(request, authenticated_user)
                messages.success(request, f"Registration successful! Welcome to Rydexa, {fullname}.")
                return redirect('dashboard')
                
            messages.success(request, "Account created! Please login.")
            return redirect('login')
        except Exception as e:
            messages.error(request, f"An error occurred: {str(e)}")
            return render(request, 'register.html')
            
    return render(request, 'register.html')


def login(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('admin_dashboard')
        return redirect('dashboard')
        
    if request.method == 'POST':
        username_or_email = request.POST.get('username', '').strip()
        password = request.POST.get('password')
        
        # Check if the user inputted an email instead of a username
        username = username_or_email
        if '@' in username_or_email:
            user_obj = User.objects.filter(email__iexact=username_or_email).first()
            if user_obj:
                username = user_obj.username
                
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            auth_login(request, user)
            messages.success(request, f"Welcome back, {user.first_name or user.username}!")
            
            next_url = request.GET.get('next')
            if next_url and url_has_allowed_host_and_scheme(next_url, {request.get_host()}, request.is_secure()):
                return redirect(next_url)

            # Direct redirect to custom admin dashboard for admins/staff
            if user.is_staff or user.is_superuser:
                return redirect('admin_dashboard')
                
            # Redirect to user panel/dashboard for customers
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username/email or password.")
            return render(request, 'login.html')
            
    return render(request, 'login.html')


@require_POST
def logout_view(request):
    auth_logout(request)
    messages.info(request, "Logged out successfully.")
    return redirect('home')


@login_required(login_url='login')
def dashboard(request):
    if request.user.is_staff:
        return redirect('admin_dashboard')
        
    # Fetch user details
    profile = Profile.objects.filter(user=request.user).first()
    bookings = Booking.objects.filter(user=request.user).order_by('-created_at')
    
    # Calculate stats
    total_bookings = bookings.count()
    completed_bookings = bookings.filter(status='completed').count()
    active_bookings = bookings.filter(status__in=['pending', 'confirmed']).count()
    total_spent = sum(b.total_cost for b in bookings if b.status in ('confirmed', 'completed'))
    
    context = {
        'profile': profile,
        'bookings': bookings,
        'total_bookings': total_bookings,
        'completed_bookings': completed_bookings,
        'active_bookings': active_bookings,
        'total_spent': total_spent
    }
    return render(request, 'user_dashboard.html', context)


@login_required(login_url='login')
def book_bike(request, bike_id):
    bike = get_object_or_404(Bike, id=bike_id)
    
    if not bike.is_available:
        messages.error(request, "This bike is not available right now.")
        return redirect('pricing')

    if request.method == 'POST':
        start_date_str = request.POST.get('start_date')
        end_date_str = request.POST.get('end_date')
        
        try:
            start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date()
            end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
            
            if start_date < timezone.localdate():
                messages.error(request, "Start date cannot be in the past.")
                return render(request, 'book_bike.html', {'bike': bike})
                
            if end_date <= start_date:
                messages.error(request, "End date must be after the start date.")
                return render(request, 'book_bike.html', {'bike': bike})
                
            delta = end_date - start_date
            days = delta.days
            
            if Booking.objects.filter(bike=bike, status__in=['pending', 'confirmed'],
                                      start_date__lt=end_date, end_date__gt=start_date).exists():
                messages.error(request, "This bike is already booked for those dates.")
                return render(request, 'book_bike.html', {'bike': bike})

            # Calculate pricing based on length of stay
            total_cost = rental_cost(bike, days)
            
            Booking.objects.create(
                user=request.user,
                bike=bike,
                start_date=start_date,
                end_date=end_date,
                total_cost=total_cost,
                status='pending'  # Admins verify this booking!
            )
            
            messages.success(request, f"Ride request submitted! Your booking for {bike.name} is pending admin verification.")
            return redirect('dashboard')
            
        except (TypeError, ValueError):
            messages.error(request, "Please choose valid dates.")
            return render(request, 'book_bike.html', {'bike': bike})
            
    return render(request, 'book_bike.html', {'bike': bike})


@login_required(login_url='login')
def admin_dashboard(request):
    if not request.user.is_staff:
        messages.error(request, "Access denied. Administrator privileges required.")
        return redirect('home')
        
    # Stats
    total_bookings = Booking.objects.count()
    active_bookings = Booking.objects.filter(status__in=['pending', 'confirmed']).count()
    total_users = User.objects.filter(is_staff=False).count()
    total_bikes = Bike.objects.count()
    
    # Calculate revenue from confirmed and completed rides
    total_revenue = sum(b.total_cost for b in Booking.objects.filter(status__in=['confirmed', 'completed']))
    
    # Lists
    bookings = Booking.objects.all().order_by('-created_at')
    bikes = Bike.objects.all().order_by('name')
    users = User.objects.filter(is_staff=False).order_by('-date_joined')
    
    context = {
        'total_bookings': total_bookings,
        'active_bookings': active_bookings,
        'total_users': total_users,
        'total_bikes': total_bikes,
        'total_revenue': total_revenue,
        'bookings': bookings,
        'bikes': bikes,
        'users': users
    }
    return render(request, 'admin_dashboard.html', context)


@login_required(login_url='login')
@require_POST
def admin_booking_action(request, booking_id, action):
    if not request.user.is_staff:
        messages.error(request, "Access denied.")
        return redirect('home')
        
    booking = get_object_or_404(Booking, id=booking_id)
    
    allowed = {'confirm': ['pending'], 'complete': ['confirmed'], 'cancel': ['pending', 'confirmed']}
    if booking.status not in allowed.get(action, []):
        messages.error(request, "This action is not allowed for this booking.")
        return redirect('admin_dashboard')

    if action == 'confirm':
        booking.status = 'confirmed'
        messages.success(request, f"Booking #{booking.id} ({booking.bike.name} for {booking.user.username}) has been verified and confirmed.")
    elif action == 'complete':
        booking.status = 'completed'
        messages.success(request, f"Booking #{booking.id} marked as completed.")
    elif action == 'cancel':
        booking.status = 'cancelled'
        messages.warning(request, f"Booking #{booking.id} has been cancelled.")
    else:
        messages.error(request, "Invalid action requested.")
        
    booking.save()
    return redirect('admin_dashboard')


@login_required(login_url='login')
@require_POST
def admin_add_bike(request):
    if not request.user.is_staff:
        messages.error(request, "Access denied.")
        return redirect('home')
        
    if request.method == 'POST':
        name = request.POST.get('name')
        bike_type = request.POST.get('bike_type')
        price_per_day = request.POST.get('price_per_day')
        price_per_week = request.POST.get('price_per_week') or None
        price_per_month = request.POST.get('price_per_month') or None
        image_name = request.POST.get('image_name') or 'bike1.png'
        description = request.POST.get('description')
        
        try:
            bike = Bike(
                name=name,
                bike_type=bike_type,
                price_per_day=price_per_day,
                price_per_week=price_per_week,
                price_per_month=price_per_month,
                image_name=image_name,
                description=description,
                is_available=True
            )
            bike.full_clean()
            if float(price_per_day) <= 0:
                raise ValueError("Price must be more than 0")
            bike.save()
            messages.success(request, f"New bike '{name}' added successfully to the catalog!")
        except Exception as e:
            messages.error(request, f"Failed to add bike: {str(e)}")
            
    return redirect('admin_dashboard')


@login_required(login_url='login')
@require_POST
def admin_delete_bike(request, bike_id):
    if not request.user.is_staff:
        messages.error(request, "Access denied.")
        return redirect('home')
        
    bike = get_object_or_404(Bike, id=bike_id)
    name = bike.name
    if bike.bookings.exists():
        bike.is_available = False
        bike.save()
        messages.warning(request, f"'{name}' has bookings, so it was marked unavailable instead of deleted.")
        return redirect('admin_dashboard')
    bike.delete()
    messages.success(request, f"Bike '{name}' has been deleted from the catalog.")
    return redirect('admin_dashboard')


def chats(request):
    if request.method == 'POST':
        data = {k: request.POST.get(k, '').strip() for k in ('name', 'mobile', 'message')}
        if all(data.values()):
            ContactMessage.objects.create(**data)
            messages.success(request, "Message sent. We will contact you soon.")
            return redirect('chats')
        messages.error(request, "Please fill in all the fields.")
    return render(request, 'chats.html')


@require_POST
def ask_question(request):
    question = request.POST.get('question', '').strip()[:300]
    name = request.POST.get('name', '').strip()[:100]
    if question and name:
        FAQ.objects.create(question=question, asked_by=name)
        messages.success(request, "Question received. It will appear here once our team answers it.")
    else:
        messages.error(request, "Please enter your name and question.")
    back = request.META.get('HTTP_REFERER', '')
    if url_has_allowed_host_and_scheme(back, {request.get_host()}, request.is_secure()):
        return redirect(back)
    return redirect('home')


@require_POST
@login_required(login_url='login')
def add_review(request):
    city = request.POST.get('city', '').strip()[:60]
    text = request.POST.get('text', '').strip()[:600]
    rating = request.POST.get('rating', '')
    if city and text and rating in ('1', '2', '3', '4', '5'):
        Review.objects.create(user=request.user, city=city, text=text, rating=int(rating))
        messages.success(request, "Thank you! Your review will appear after approval.")
    else:
        messages.error(request, "Please fill in all the fields.")
    return redirect('reviews')
