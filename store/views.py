"""
Views for Maicha eCommerce Store
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from django.db import transaction

from .models import Profile, OTPVerification, Category, Product
from .forms import SignupForm, OTPForm, LoginForm, ProfileUpdateForm


# ─── Home Page ────────────────────────────────────────────────────────────────
def home(request):
    featured_products = Product.objects.filter(is_featured=True, is_active=True)[:6]
    bestsellers = Product.objects.filter(is_bestseller=True, is_active=True)[:4]
    categories = Category.objects.all()[:4]
    context = {
        'featured_products': featured_products,
        'bestsellers': bestsellers,
        'categories': categories,
    }
    return render(request, 'store/home.html', context)


# ─── About Page ───────────────────────────────────────────────────────────────
def about(request):
    return render(request, 'store/about.html')


# ─── Products Page ────────────────────────────────────────────────────────────
def products(request):
    categories = Category.objects.prefetch_related('products').all()
    selected_category = request.GET.get('category')
    if selected_category:
        categories = categories.filter(slug=selected_category)
    context = {
        'categories': categories,
        'selected_category': selected_category,
    }
    return render(request, 'store/products.html', context)


# ─── Signup ───────────────────────────────────────────────────────────────────
def signup(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = SignupForm()

    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            # Store form data in session temporarily (before OTP verification)
            request.session['signup_data'] = {
                'full_name': form.cleaned_data['full_name'],
                'email': form.cleaned_data['email'],
                'phone': form.cleaned_data['phone'],
                'date_of_birth': str(form.cleaned_data['date_of_birth']),
                'password': form.cleaned_data['password'],
            }

            # Generate and save OTP
            email = form.cleaned_data['email']
            OTPVerification.objects.filter(email=email).delete()  # Remove old OTPs
            otp_code = OTPVerification.generate_otp()
            OTPVerification.objects.create(email=email, otp=otp_code)

            # Send OTP email
            _send_otp_email(email, otp_code, form.cleaned_data['full_name'])

            messages.success(request, f"OTP sent to {email}. Please verify to complete registration.")
            return redirect('verify_otp')

    return render(request, 'store/signup.html', {'form': form})


def _send_otp_email(email, otp_code, name):
    """Helper: send OTP verification email"""
    subject = "Verify Your Maicha Account - OTP"
    message = f"""
Hello {name},

Welcome to Maicha! 🌿

Your verification OTP is: {otp_code}

This OTP is valid for {settings.OTP_EXPIRY_MINUTES} minutes.

If you didn't request this, please ignore this email.

With love,
Team Maicha
"""
    try:
        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [email])
    except Exception:
        pass  # In dev, email goes to console


# ─── OTP Verification ─────────────────────────────────────────────────────────
def verify_otp(request):
    signup_data = request.session.get('signup_data')
    if not signup_data:
        messages.error(request, "Session expired. Please sign up again.")
        return redirect('signup')

    form = OTPForm()

    if request.method == 'POST':
        form = OTPForm(request.POST)
        if form.is_valid():
            otp_input = form.cleaned_data['otp']
            email = signup_data['email']

            try:
                otp_obj = OTPVerification.objects.filter(
                    email=email, is_verified=False
                ).latest('created_at')

                if otp_obj.is_expired():
                    messages.error(request, "OTP has expired. Please request a new one.")
                elif otp_obj.otp != otp_input:
                    messages.error(request, "Invalid OTP. Please try again.")
                else:
                    # OTP verified — create user
                    with transaction.atomic():
                        first_name, *last_parts = signup_data['full_name'].split()
                        last_name = ' '.join(last_parts)
                        user = User.objects.create_user(
                            username=email,
                            email=email,
                            password=signup_data['password'],
                            first_name=first_name,
                            last_name=last_name,
                        )
                        from datetime import date
                        dob = date.fromisoformat(signup_data['date_of_birth'])
                        Profile.objects.create(
                            user=user,
                            phone=signup_data['phone'],
                            date_of_birth=dob,
                        )
                        otp_obj.is_verified = True
                        otp_obj.save()

                    # Cleanup session
                    del request.session['signup_data']
                    messages.success(request, "Account created successfully! Please log in.")
                    return redirect('login')

            except OTPVerification.DoesNotExist:
                messages.error(request, "No OTP found. Please sign up again.")

    return render(request, 'store/verify_otp.html', {
        'form': form,
        'email': signup_data.get('email', '')
    })


def resend_otp(request):
    """Resend OTP to the email in session"""
    signup_data = request.session.get('signup_data')
    if not signup_data:
        return redirect('signup')
    email = signup_data['email']
    OTPVerification.objects.filter(email=email).delete()
    otp_code = OTPVerification.generate_otp()
    OTPVerification.objects.create(email=email, otp=otp_code)
    _send_otp_email(email, otp_code, signup_data['full_name'])
    messages.success(request, f"New OTP sent to {email}.")
    return redirect('verify_otp')


# ─── Login ────────────────────────────────────────────────────────────────────
def user_login(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = LoginForm()

    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email'].lower().strip()
            password = form.cleaned_data['password']
            user = authenticate(request, username=email, password=password)
            if user:
                login(request, user)
                next_url = request.GET.get('next', 'home')
                messages.success(request, f"Welcome back, {user.first_name}!")
                return redirect(next_url)
            else:
                messages.error(request, "Invalid email or password.")

    return render(request, 'store/login.html', {'form': form})


# ─── Logout ───────────────────────────────────────────────────────────────────
def user_logout(request):
    logout(request)
    messages.success(request, "You've been logged out. See you soon!")
    return redirect('home')


# ─── Profile ──────────────────────────────────────────────────────────────────
@login_required
def profile(request):
    user = request.user
    profile_obj, _ = Profile.objects.get_or_create(user=user)

    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES)
        if form.is_valid():
            full_name = form.cleaned_data['full_name']
            parts = full_name.split(' ', 1)
            user.first_name = parts[0]
            user.last_name = parts[1] if len(parts) > 1 else ''
            user.save()

            profile_obj.phone = form.cleaned_data.get('phone', profile_obj.phone)
            if form.cleaned_data.get('date_of_birth'):
                profile_obj.date_of_birth = form.cleaned_data['date_of_birth']
            if form.cleaned_data.get('avatar'):
                profile_obj.avatar = form.cleaned_data['avatar']
            profile_obj.save()

            messages.success(request, "Profile updated successfully!")
            return redirect('profile')
    else:
        form = ProfileUpdateForm(initial={
            'full_name': user.get_full_name(),
            'phone': profile_obj.phone,
            'date_of_birth': profile_obj.date_of_birth,
        })

    return render(request, 'store/profile.html', {
        'form': form,
        'profile': profile_obj,
    })
