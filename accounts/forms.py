
from django import forms
from django.contrib.auth import password_validation
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


class RegistrationForm(forms.Form):
    name = forms.CharField(
        label='Full name',
        max_length=150
    )

    email = forms.EmailField(
        label='Email'
    )

    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput,
        help_text=(
            'Use at least 10 characters with upper/lowercase letters, '
            'a number, and a symbol. Avoid common passwords.'
        ),
    )

    confirm_password = forms.CharField(
        label='Confirm password',
        widget=forms.PasswordInput
    )

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        # Check whether the email is already used as a username
        if User.objects.filter(username__iexact=email).exists():
            raise forms.ValidationError(
                'This email is already registered. Please log in or use another email.'
            )

        # Check whether the email is already registered in another account
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'This email is already registered. Please log in or use another email.'
            )

        return email

    def clean_password(self):
        password = self.cleaned_data['password']

        if len(password) < 10:
            raise forms.ValidationError(
                'Password must be at least 10 characters long.'
            )

        if not any(c.isupper() for c in password) or not any(c.islower() for c in password):
            raise forms.ValidationError(
                'Password must contain both uppercase and lowercase letters.'
            )

        if not any(c.isdigit() for c in password):
            raise forms.ValidationError(
                'Password must contain at least one number.'
            )

        if not any(not c.isalnum() for c in password):
            raise forms.ValidationError(
                'Password must contain at least one symbol.'
            )

        try:
            password_validation.validate_password(password)
        except ValidationError as exc:
            raise forms.ValidationError(exc.messages)

        return password

    def clean(self):
        cleaned = super().clean()

        password = cleaned.get('password')
        confirm_password = cleaned.get('confirm_password')

        if password and confirm_password and password != confirm_password:
            self.add_error(
                'confirm_password',
                'The two passwords do not match.'
            )

        return cleaned
