from django import forms
import re
from html import escape


class SubscriptionForm(forms.Form):
    """
    Subscription form with comprehensive validation
    """
    COUNTRY_CHOICES = [
        ('', 'Select Country'),
        ('US', 'United States'),
        ('GB', 'United Kingdom'),
        ('IN', 'India'),
    ]

    EXPERIENCE_CHOICES = [
        ('', 'Select Experience'),
        ('beginner', 'Beginner (0-1 years)'),
        ('intermediate', 'Intermediate (1-3 years)'),
        ('advanced', 'Advanced (3-5 years)'),
        ('expert', 'Expert (5+ years)'),
    ]

    first_name = forms.CharField(
        max_length=50,
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'First Name',
            'class': 'form-input',
            'id': 'firstName'
        })
    )

    last_name = forms.CharField(
        max_length=50,
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'Last Name',
            'class': 'form-input',
            'id': 'lastName'
        })
    )

    email = forms.EmailField(
        max_length=100,
        required=True,
        widget=forms.EmailInput(attrs={
            'placeholder': 'Email',
            'class': 'form-input',
            'id': 'email'
        })
    )

    country = forms.ChoiceField(
        choices=COUNTRY_CHOICES,
        required=True,
        widget=forms.Select(attrs={
            'class': 'form-input form-select',
            'id': 'country'
        })
    )

    country_code = forms.CharField(
        max_length=5,
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': 'Code',
            'class': 'form-input',
            'id': 'countryCode',
            'readonly': 'readonly'
        })
    )

    phone = forms.CharField(
        max_length=15,
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'Phone',
            'class': 'form-input',
            'id': 'phone',
            'type': 'tel'
        })
    )

    experience = forms.ChoiceField(
        choices=EXPERIENCE_CHOICES,
        required=True,
        widget=forms.Select(attrs={
            'class': 'form-input form-select',
            'id': 'experience'
        })
    )

    terms_accepted = forms.BooleanField(
        required=True,
        widget=forms.CheckboxInput(attrs={
            'class': 'form-checkbox',
            'id': 'termsAccepted'
        })
    )

    def clean_first_name(self):
        """Validate first name"""
        first_name = self.cleaned_data.get('first_name', '').strip()

        first_name = escape(first_name)

        if not first_name:
            raise forms.ValidationError("First name is required.")

        if len(first_name) < 2:
            raise forms.ValidationError("First name must be at least 2 characters long.")

        if len(first_name) > 50:
            raise forms.ValidationError("First name cannot exceed 50 characters.")

        if not re.match(r"^[a-zA-Z\s'\-]+$", first_name):
            raise forms.ValidationError("First name can only contain letters, spaces, hyphens, and apostrophes.")

        return first_name

    def clean_last_name(self):
        """Validate last name"""
        last_name = self.cleaned_data.get('last_name', '').strip()

        last_name = escape(last_name)

        if not last_name:
            raise forms.ValidationError("Last name is required.")

        if len(last_name) < 2:
            raise forms.ValidationError("Last name must be at least 2 characters long.")

        if len(last_name) > 50:
            raise forms.ValidationError("Last name cannot exceed 50 characters.")

        if not re.match(r"^[a-zA-Z\s'\-]+$", last_name):
            raise forms.ValidationError("Last name can only contain letters, spaces, hyphens, and apostrophes.")

        return last_name

    def clean_email(self):
        """Validate email"""
        email = self.cleaned_data.get('email', '').strip().lower()

        email = escape(email)

        if not email:
            raise forms.ValidationError("Email is required.")

        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, email):
            raise forms.ValidationError("Please enter a valid email address.")

        dangerous_patterns = ['<script', 'javascript:', 'onerror=', 'onclick=']
        for pattern in dangerous_patterns:
            if pattern in email.lower():
                raise forms.ValidationError("Invalid email format.")

        return email

    def clean_phone(self):
        """Validate phone number"""
        phone = self.cleaned_data.get('phone', '').strip()

        phone_digits = re.sub(r'\D', '', phone)

        if not phone_digits:
            raise forms.ValidationError("Phone number is required.")

        if len(phone_digits) < 7:
            raise forms.ValidationError("Phone number must be at least 7 digits.")

        if len(phone_digits) > 15:
            raise forms.ValidationError("Phone number cannot exceed 15 digits.")

        if not phone_digits.isdigit():
            raise forms.ValidationError("Phone number can only contain digits.")

        return phone_digits

    def clean_country(self):
        """Validate country selection"""
        country = self.cleaned_data.get('country', '')

        if not country:
            raise forms.ValidationError("Please select a country.")

        valid_countries = [choice[0] for choice in self.COUNTRY_CHOICES if choice[0]]
        if country not in valid_countries:
            raise forms.ValidationError("Invalid country selection.")

        return country

    def clean_experience(self):
        """Validate experience selection"""
        experience = self.cleaned_data.get('experience', '')

        if not experience:
            raise forms.ValidationError("Please select your experience level.")

        valid_experiences = [choice[0] for choice in self.EXPERIENCE_CHOICES if choice[0]]
        if experience not in valid_experiences:
            raise forms.ValidationError("Invalid experience selection.")

        return experience

    def clean_terms_accepted(self):
        """Validate terms acceptance"""
        terms_accepted = self.cleaned_data.get('terms_accepted', False)

        if not terms_accepted:
            raise forms.ValidationError("You must accept the Privacy Policy and Terms and Conditions.")

        return terms_accepted
