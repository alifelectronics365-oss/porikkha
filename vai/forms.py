from django import forms
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from vai.models import AccountRegistration

class SignupForm(forms.Form):
    identifier = forms.CharField(
        label="Email or Mobile",
        widget=forms.TextInput(attrs={'maxlength': '30'})
    )
    pin = forms.CharField(widget=forms.PasswordInput, min_length=4, max_length=6)

    def clean_identifier(self):
        identifier = self.cleaned_data['identifier'].strip()

        # Detect if email or mobile
        try:
            validate_email(identifier)
            self.is_email = True
        except ValidationError:
            # Mobile: digits only
            if not identifier.isdigit():
                raise forms.ValidationError("Mobile number must contain only digits.")
            self.is_email = False

        return identifier

    def save(self, commit=True):
        identifier = self.cleaned_data['identifier']
        pin = self.cleaned_data['pin']

        account = AccountRegistration()

        if self.is_email:
            account.email = identifier
        else:
            account.mobile = identifier

        account.set_pin(pin)

        if commit:
            account.save()

        return account
