from django.shortcuts import render , redirect
from .models import CustomUser
from django.contrib.auth.hashers import check_password
from django.core.mail import send_mail
#from django.http import HttpResponse
from django.utils import timezone
import random
from datetime import timedelta
from django.contrib.auth.hashers import make_password



def login_view(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        try:
            user = CustomUser.objects.get(email=email)

            # Check if verified
            if not user.is_verified:
                return render(request, 'login.html', {'error': 'Email not verified'})

            # Check password
            if check_password(password, user.password):
                #creating sessions 
                request.session['user_id']=user.id
                request.session['user_email'] = user.email

                return redirect('index')
            
            else:
                return render(request, 'login.html', {'error': 'Invalid Password'})

        except CustomUser.DoesNotExist:
            return render(request, 'login.html', {'error': 'User not found'})

    return render(request, 'login.html')


def index_view(request):
    if 'user_id' not in request.session:
        return redirect('/login')
    
    return render(request, 'index.html')


def register1_view(request):
    if request.method == 'POST':
        print("POST request recieved")
        email = request.POST['email']
        print(email)

        otp = str(random.randint(100000,999999))

        user,created = CustomUser.objects.get_or_create(email=email)
        user.otp = otp
        user.otp_created_at = timezone.now()
        user.save()

        send_mail(
            'Your OTP Code',
            f'Your OTP is {otp}',
            'Your_email@gmail.com',
            [email],
            fail_silently=False,
        )

        request.session['email']= email
        return redirect('verify_otp')
    return render(request,'register1.html')


def verify_otp(request):
    if request.method == 'POST':
        entered_otp = request.POST['otp']
        email = request.session.get('email')

        try:
            user = CustomUser.objects.get(
                email=email
            )
            
            #checking time
            if timezone.now()>user.otp_created_at +timedelta(minutes=5):
                return render(request,'verify.html', {'error':'OTP expired'})
            
            if user.otp ==entered_otp:
                user.is_verified = True
                user.save()
                return redirect('/accounts/register-form')

            else:
                return render(request,'verify.html', {'error':'OTP expired'})
            
        except CustomUser.DoesNotExist:
            return redirect('/register')
        
    return render(request,'verify.html')


def resend_otp(request):
    email = request.session.get('email')

    if not email:
        return redirect('/register')
    
    try:
        user = CustomUser.objects.get(
            email=email
        )

        # to generate a new otp for resending
        otp = str(random.randint(100000,999999))
        user.otp = otp
        user.otp_created_at = timezone.now()
        user.save()

        # the resended mail
        send_mail(
            'Your New OTP',
            f'Your New OTP is {otp}',
            'your_email@gmail.com',
            [email],
            fail_silently=False,
        )
    except CustomUser.DoesNotExist:
        return redirect('/register')
    return redirect('/verify-otp')


def logout_view(request):
    request.session.flush()
    return redirect('/accounts/login/')


def register_form(request):
    email = request.session.get('email')

    if not email:
        return redirect('/accounts/register/')

    if request.method == 'POST':
        name = request.POST['name']
        password = request.POST['password']

        user = CustomUser.objects.get(email=email)
        user.name = name
        user.password = make_password(password)
        user.save()

        return redirect('/accounts/login/')

    return render(request, 'register_form.html')

