from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from .forms import CustomUserCreationForm, UserProfileForm, CustomUserChangeForm
from .models import UserProfile

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user)
            login(request, user)  # Auto-login after registration
            messages.success(request, 'Your account has been created! You are now logged in.')
            return redirect('core:home')
    else:
        form = CustomUserCreationForm()

    return render(request, 'users/register.html', {'form': form})

@login_required
def profile(request):
    if request.method == 'POST':
        user_form = CustomUserChangeForm(request.POST, instance=request.user)
        profile_form = UserProfileForm(request.POST, request.FILES, instance=request.user.userprofile)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Your profile has been updated!')
            return redirect('users:profile')
    else:
        user_form = CustomUserChangeForm(instance=request.user)
        profile_form = UserProfileForm(instance=request.user.userprofile)

    return render(request, 'users/profile.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })
import random
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from .models import CustomUser

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        user = CustomUser.objects.filter(email=email).first()
        if user:
            otp = str(random.randint(100000, 999999))
            user.otp = otp
            user.otp_created_at = timezone.now()
            user.save()
            
            # DIRECT PRINT FOR DEBUGGING
            print("\n" + "="*30)
            print(f"DEBUG OTP: {otp}")
            print("="*30 + "\n")
            
            # SHOW IN BROWSER FOR DEBUGGING
            messages.success(request, f"DEBUG MODE: Your OTP is {otp}")
            
            # Send OTP (Console backend in dev)
            print(f"OTP for {email}: {otp}")
            send_mail(
                'Your Login OTP',
                f'Your OTP is {otp}',
                'noreply@tastybites.com',
                [email],
                fail_silently=False,
            )
            
            request.session['otp_email'] = email
            return redirect('users:verify_otp')
        else:
            messages.error(request, 'No user found with this email.')
            
    return render(request, 'users/login_otp.html')

def verify_otp_view(request):
    email = request.session.get('otp_email')
    if not email:
        return redirect('users:login')
        
    if request.method == 'POST':
        otp = request.POST.get('otp')
        user = CustomUser.objects.filter(email=email).first()
        if user:
            if user.otp == otp:
                # Check expiration (e.g., 10 mins)
                if user.otp_created_at and (timezone.now() - user.otp_created_at).seconds < 600:
                    login(request, user)
                    user.otp = None # Clear OTP
                    user.save()
                    del request.session['otp_email']
                    return redirect('core:home')
                else:
                    messages.error(request, 'OTP expired.')
            else:
                messages.error(request, 'Invalid OTP.')
        else:
            messages.error(request, 'User not found.')
            
    return render(request, 'users/verify_otp.html', {'email': email})
