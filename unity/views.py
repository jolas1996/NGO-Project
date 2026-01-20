from django.shortcuts import render, redirect, get_object_or_404
from django.core.mail import send_mail
from django.conf import settings
from datetime import datetime

import pytz
total_time_package = datetime.now(pytz.timezone("Africa/Lagos"))
from unity.models import * # the asterik here implies import all the tables in our models
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from dateutil.parser import parse

from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count
from django.db.models.functions import TruncMonth
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User

# Create your views here.


def homepage(request):
    # lets render our variable to the html home page
    return render(request, 'home.html')

def aboutpage(request):
    return render(request, 'about.html')

def supportpage(request):
    return render(request, 'support.html')

def educationpage(request):
    return render(request, 'education.html')

def empowerpage(request):
    return render(request, 'empower.html')

def contactpage(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        Contact.objects.create(name=name, email=email, subject=subject, message=message)
        messages.success(request, "Your message has been sent successfully! We will contact you shortly.")
        return redirect('contact')
    return render(request, 'contact.html')

def donationpage(request):
    return render(request, 'donation.html')

def thank_you_page(request):
    return render(request, 'thank_you.html')

def donate(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        amount = request.POST.get('amount')
        donation_type = request.POST.get('donation_type')
        payment_method = request.POST.get('payment_method')

        Donation.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            amount=amount,
            donation_type=donation_type,
            payment_method=payment_method
        )

        # Send confirmation email
        subject = "Thank You for Your Donation - HopeForAll"
        message = f"Dear {first_name} {last_name},\n\nThank you for your generous donation of ${amount}.\n\nYour support helps us continue our mission to bring hope and resources to those in need.\n\nWarm regards,\nThe HopeForAll Team"
        email_from = settings.EMAIL_HOST_USER
        recipient_list = [email]
        
        send_mail(subject, message, email_from, recipient_list, fail_silently=True)

        # Redirect to the thank you page on success
        return redirect('thank_you')
    return redirect('donation')

def volunteerpage(request):
    """Render the volunteer info/signup page."""
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        skills = request.POST.get('skills')
        availability = request.POST.get('availability')
        message = request.POST.get('message')

        Volunteer.objects.create(
            name=name, email=email, phone=phone, 
            skills=skills, availability=availability, message=message
        )
        messages.success(request, "Thank you for volunteering! We will be in touch soon.")
        return redirect('volunteer')
    return render(request, 'volunteer.html')

def subscribe(request):
    if request.method == "POST":
        email = request.POST.get('email')
        if email:
            if Newsletter.objects.filter(email=email).exists():
                messages.info(request, "You are already subscribed!")
            else:
                Newsletter.objects.create(email=email)
                messages.success(request, "Thank you for subscribing to our newsletter!")
        else:
            messages.error(request, "Please provide a valid email address.")
        return redirect('home')
    return render(request, 'subscribe.html')

def login192610page(request):

    if request.method == "POST":
        # Accept either username or email in the same field (try both)
        identifier = request.POST.get('username') or request.POST.get('email') or ""
        password = request.POST.get('password') or ""
        next_url = request.POST.get('next') or request.GET.get('next')

        # First try to authenticate assuming identifier is a username
        user = authenticate(request, username=identifier, password=password)

        # If that fails, try to treat identifier as an email and look up the username
        if user is None:
            try:
                user_obj = User.objects.get(email__iexact=identifier)
                user = authenticate(request, username=user_obj.username, password=password)
            except User.DoesNotExist:
                user = None

        if user is not None:
            if not user.is_active:
                messages.info(request, "Your account is disabled.")
                return redirect('/login192610/')
            login(request, user)
            messages.success(request, f"Welcome back, {user.first_name or user.username}!")

            # Redirect to `next` if provided, else choose based on privileges
            if next_url:
                return redirect(next_url)
            if user.is_superuser:
                return redirect('admin_dashboard')
            return redirect('home')
        else:
            messages.error(request, "Invalid username/email or password.")
            return redirect('login192610')
    else:
        # GET -> render login page; use the existing template `login192610.html`.
        return render(request, 'login192610.html')


def logout192610page(request):
    """logout the user and render logout confirmation page."""
    from django.contrib.auth import logout
    logout(request)
    messages.info(request, "You have been logged out.")
    return render(request, 'logout192610.html')


def admin_signup192610page(request):
    if request.method == "POST":
        #Get all data & submit to database
        name = request.POST.get('name')
        get_email = request.POST.get('email')
        phone = request.POST.get('phone')
        dob = request.POST.get('dob')
        ph = request.POST.get('ph')
        gender = request.POST.get('gender')
        location = request.POST.get('location')
        get_username = request.POST.get('username')
        get_password = request.POST.get('password')

        # check for existing user name and email
        if User.objects.filter(username=get_username).exists() or User.objects.filter(email=get_email).exists():
            messages.info(request, "Email or Username already exists in our records!")
            return redirect('admin_signup192610')
        else:
            # Free to submit to database
            # 1. Lets submit to auth_user which is the default django table for sign up
            # password  is_superuser  username  first_name    email 

            # Create a proper superuser account for admin signups
            # Use create_superuser for clarity; set first_name after creation
            auth_user_submit = User.objects.create_superuser(username=get_username, email=get_email, password=get_password)
            auth_user_submit.first_name = name
            auth_user_submit.is_staff = True
            auth_user_submit.save()
            
            # 2. Lets submit to sign up which is the table we created and houses all other sign up info
            # name	email	phone	dob	ph	gender	Location	username	is_superuser
            if "fileToUpload" in request.FILES:
                get_passport = request.FILES['fileToUpload']
            else:
                get_passport = "abc.jpg"

            signup_submit = Signup.objects.create(name=name, email=get_email, phone=phone, dob=dob, ph=ph, gender=gender, location=location, username=get_username, is_superuser = 1, passport=get_passport, user=auth_user_submit)
            signup_submit.save()

            messages.info(request, f"{name}, you have been  registered as an admin.")
            return redirect('login192610')
        
    else:
       return render(request, 'admin_signup192610.html')
    
@login_required
def admin_dashboard199610page(request):
    """Render the admin dashboard page."""
    if not request.user.is_superuser:
        messages.error(request, "You do not have permission to access this page.")
        return redirect('home')

    # 1. KPI Cards Data
    total_donations = Donation.objects.aggregate(Sum('amount'))['amount__sum'] or 0
    total_volunteers = Volunteer.objects.count()
    total_subscribers = Newsletter.objects.count()
    total_users = Signup.objects.count()

    # 2. Recent Activity
    recent_donations = Donation.objects.order_by('-date')[:5]
    recent_volunteers = Volunteer.objects.order_by('-date')[:5]

    # 3. Monthly Revenue Data (for table)
    monthly_data = Donation.objects.annotate(month=TruncMonth('date')).values('month').annotate(total=Sum('amount')).order_by('month')
    
    monthly_revenue_data = []
    for entry in monthly_data:
        if entry['month']:
            month_label = entry['month'].strftime('%b %Y')
            amount = float(entry['total'])
            monthly_revenue_data.append((month_label, amount))
    
    context = {'total_donations': total_donations, 'total_volunteers': total_volunteers, 'total_subscribers': total_subscribers, 'total_users': total_users, 'recent_donations': recent_donations, 'recent_volunteers': recent_volunteers, 'monthly_revenue_data': monthly_revenue_data}
    return render(request, 'admin_dashboard199610.html', context)

@login_required
def admin_donations_page(request):
    """Render the admin donations list page."""
    if not request.user.is_superuser:
        messages.error(request, "You do not have permission to access this page.")
        return redirect('home')
    
    donations = Donation.objects.all().order_by('-date')
    return render(request, 'admin_donations.html', {'donations': donations})


@login_required
def admin_edit_donation(request, donation_id):
    """Edit a donation record."""
    if not request.user.is_superuser:
        messages.error(request, "You do not have permission to access this page.")
        return redirect('home')

    donation = get_object_or_404(Donation, pk=donation_id)
    if request.method == 'POST':
        donation.first_name = request.POST.get('first_name', donation.first_name)
        donation.last_name = request.POST.get('last_name', donation.last_name)
        donation.email = request.POST.get('email', donation.email)
        amount = request.POST.get('amount')
        try:
            donation.amount = float(amount) if amount is not None and amount != '' else donation.amount
        except ValueError:
            messages.error(request, 'Invalid amount provided.')
            return render(request, 'admin_edit_donation.html', {'donation': donation})

        donation.donation_type = request.POST.get('donation_type', donation.donation_type)
        donation.payment_method = request.POST.get('payment_method', donation.payment_method)
        donation.save()
        messages.success(request, 'Donation updated successfully.')
        return redirect('admin_donations')

    return render(request, 'admin_edit_donation.html', {'donation': donation})


@login_required
def admin_delete_donation(request, donation_id):
    """Delete a donation record."""
    if not request.user.is_superuser:
        messages.error(request, "You do not have permission to access this page.")
        return redirect('home')

    donation = get_object_or_404(Donation, pk=donation_id)
    if request.method == 'POST':
        donation.delete()
        messages.success(request, 'Donation deleted.')
    return redirect('admin_donations')

@login_required
def admin_users_page(request):
    """Render the admin users list page."""
    if not request.user.is_superuser:
        messages.error(request, "You do not have permission to access this page.")
        return redirect('home')
    
    users = Signup.objects.all()
    return render(request, 'admin_users.html', {'users': users})

@login_required
def admin_create_user_page(request):
    """Render the admin create user page and handle submission."""
    if not request.user.is_superuser:
        messages.error(request, "You do not have permission to access this page.")
        return redirect('home')

    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        dob = request.POST.get('dob')
        gender = request.POST.get('gender')
        location = request.POST.get('location')
        username = request.POST.get('username')
        password = request.POST.get('password')
        is_admin_check = request.POST.get('is_admin')

        if User.objects.filter(username=username).exists() or User.objects.filter(email=email).exists():
            messages.error(request, "Email or Username already exists!")
            return redirect('admin_create_user')
        
        # Create Auth User
        if is_admin_check:
            user = User.objects.create_superuser(username=username, email=email, password=password)
            user.is_staff = True
            is_superuser_val = "1"
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            is_superuser_val = "0"
        
        user.first_name = name
        user.save()

        # Create Signup Profile
        passport = request.FILES.get('fileToUpload', 'abc.jpg')
        
        Signup.objects.create(
            user=user, name=name, email=email, phone=phone, dob=dob, 
            gender=gender, location=location, username=username, 
            password=password, is_superuser=is_superuser_val, passport=passport
        )

        messages.success(request, f"User {name} created successfully.")
        return redirect('admin_users')

    return render(request, 'admin_create_user.html')

@login_required
def admin_subscribers_page(request):
    """Render the admin subscribers list page."""
    if not request.user.is_superuser:
        messages.error(request, "You do not have permission to access this page.")
        return redirect('home')
    
    subscribers = Newsletter.objects.all().order_by('-date_subscribed')
    return render(request, 'admin_subscribers.html', {'subscribers': subscribers})


@login_required
def admin_volunteers_page(request):
    """Render the admin volunteers list page."""
    if not request.user.is_superuser:
        messages.error(request, "You do not have permission to access this page.")
        return redirect('home')
    
    volunteers = Volunteer.objects.all().order_by('-date')
    return render(request, 'admin_volunteers.html', {'volunteers': volunteers})


@login_required
def admin_analytics_page(request):
    """Render the analytics dashboard page."""
    if not request.user.is_superuser:
        messages.error(request, "You do not have permission to access this page.")
        return redirect('home')
    
    # Get all statistics
    total_donations = Donation.objects.aggregate(Sum('amount'))['amount__sum'] or 0
    total_users = Signup.objects.count()
    total_volunteers = Volunteer.objects.count()
    total_subscribers = Newsletter.objects.count()
    
    # Get context data
    context = {
        'total_donations': total_donations,
        'total_users': total_users,
        'total_volunteers': total_volunteers,
        'total_subscribers': total_subscribers,
        'current_month_donations': total_donations,
        'current_month_users': total_users,
        'current_month_volunteers': total_volunteers,
        'current_month_subscribers': total_subscribers,
    }
    
    return render(request, 'admin_analytics.html', context)

@login_required
def admin_settings_page(request):
    """Render the settings page."""
    if not request.user.is_superuser:
        messages.error(request, "You do not have permission to access this page.")
        return redirect('home')
    
    if request.method == 'POST':
        # Handle settings update
        messages.success(request, "Settings updated successfully!")
        return redirect('admin_settings')
    
    context = {
        'page_title': 'Settings',
    }
    
    return render(request, 'admin_settings.html', context)

def analytics_page(request):
    """Render the public analytics page."""
    # Get all statistics
    total_donations = Donation.objects.aggregate(Sum('amount'))['amount__sum'] or 0
    total_users = Signup.objects.count()
    total_volunteers = Volunteer.objects.count()
    total_subscribers = Newsletter.objects.count()
    
    # Get context data
    context = {
        'total_donations': total_donations,
        'total_users': total_users,
        'total_volunteers': total_volunteers,
        'total_subscribers': total_subscribers,
        'monthly_donations': total_donations,
        'monthly_users': total_users,
        'monthly_volunteers': total_volunteers,
        'monthly_subscribers': total_subscribers,
        'weekly_engagement': 'High',
        'avg_donation': 50.00,
        'active_volunteers': total_volunteers,
        'campaign_views': total_users * 3,
    }
    
    return render(request, 'analytics.html', context)