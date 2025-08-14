from django.shortcuts import render, redirect
from django.contrib import messages
from vai.forms import SignupForm

import random
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import send_mail
from .forms import SignupForm
from .models import AccountRegistration

# For SMS sending (Twilio example)
# from twilio.rest import Client

def signup_view(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            account = form.save(commit=False)
            account.set_pin(form.cleaned_data['pin'])
            account.save()

            otp = account.generate_otp()

            if account.email:
                
                print(f"SMS to {account.email}: {otp}")  # Dev placeholder
            elif account.mobile:
                # Example Twilio SMS sending
                # client = Client("TWILIO_SID", "TWILIO_AUTH_TOKEN")
                # client.messages.create(
                #     to=account.mobile,
                #     from_="+1234567890",
                #     body=f"Your OTP is: {otp}"
                # )
                print(f"SMS to {account.mobile}: {otp}")  # Dev placeholder

            messages.success(request, "OTP sent! Please verify.")
            return redirect("verify_otp", account_id=account.id)
    else:
        form = SignupForm()

    return render(request, "vai/signup.html", {"form": form})


def verify_otp_view(request, account_id):
    account = get_object_or_404(AccountRegistration, id=account_id)

    if request.method == "POST":
        entered_otp = request.POST.get("otp")
        if account.verify_otp(entered_otp):
            account.is_verified = True
            account.otp_code = None  # clear OTP
            account.save()
            messages.success(request, "Your account is verified! You can now log in.")
            return redirect("signup")  # change to your login URL
        else:
            messages.error(request, "Invalid OTP. Please try again.")

    return render(request, "vai/verify_otp.html", {"account": account})
