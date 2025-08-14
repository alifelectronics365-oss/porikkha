from django.contrib.auth.hashers import make_password, check_password
from django.db import models
import random
class AccountRegistration(models.Model):
    email = models.EmailField(unique=True, null=True, blank=True)
    mobile = models.CharField(max_length=15, unique=True, null=True, blank=True)
    pin = models.CharField(max_length=11)  # Hashed PIN

    otp_code = models.CharField(max_length=6, null=True, blank=True)
    is_verified = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def set_pin(self, raw_pin):
        self.pin = make_password(raw_pin)

    def check_pin(self, raw_pin):
        return check_password(raw_pin, self.pin)
    
    def generate_otp(self):
        """Generate a 6-digit OTP and save it."""
        self.otp_code = str(random.randint(100000, 999999))
        self.save()
        return self.otp_code

    def verify_otp(self, otp):
        """Check if the given OTP matches."""
        return self.otp_code == otp

    def __str__(self):
        return self.email if self.email else self.mobile
