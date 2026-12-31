# ============================================================
#  apps/accounts/forms.py
# ============================================================
from django import forms
from django.contrib.auth.forms import PasswordChangeForm
from .models import User, StudentProfile, InstructorProfile


class StudentRegistrationForm(forms.ModelForm):
    password  = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Password'}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Confirm Password'}),
                                label='Confirm Password')

    class Meta:
        model  = User
        fields = ['first_name', 'last_name', 'username', 'email', 'password', 'password2']
        widgets = {
            'first_name': forms.TextInput(attrs={'placeholder': 'First Name'}),
            'last_name':  forms.TextInput(attrs={'placeholder': 'Last Name'}),
            'username':   forms.TextInput(attrs={'placeholder': 'Username'}),
            'email':      forms.EmailInput(attrs={'placeholder': 'Email Address'}),
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('This email address is already registered.')
        return email

    def clean(self):
        cleaned = super().clean()
        p1 = cleaned.get('password')
        p2 = cleaned.get('password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError('Passwords do not match.')
        return cleaned

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        user.role = User.ROLE_STUDENT
        if commit:
            user.save()
        return user


class InstructorRegistrationForm(forms.ModelForm):
    password  = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Password'}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Confirm Password'}),
                                label='Confirm Password')
    expertise = forms.CharField(max_length=255, required=False,
                                widget=forms.TextInput(attrs={'placeholder': 'e.g. Python, Web Development, Data Science'}))

    class Meta:
        model  = User
        fields = ['first_name', 'last_name', 'username', 'email', 'password', 'password2']
        widgets = {
            'first_name': forms.TextInput(attrs={'placeholder': 'First Name'}),
            'last_name':  forms.TextInput(attrs={'placeholder': 'Last Name'}),
            'username':   forms.TextInput(attrs={'placeholder': 'Username'}),
            'email':      forms.EmailInput(attrs={'placeholder': 'Email Address'}),
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('This email address is already registered.')
        return email

    def clean(self):
        cleaned = super().clean()
        p1 = cleaned.get('password')
        p2 = cleaned.get('password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError('Passwords do not match.')
        return cleaned

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        user.role = User.ROLE_INSTRUCTOR
        user.is_approved = True
        if commit:
            user.save()
            # Update expertise on the auto-created profile
            if hasattr(user, 'instructor_profile'):
                user.instructor_profile.expertise = self.cleaned_data.get('expertise', '')
                user.instructor_profile.save()
        return user


class LoginForm(forms.Form):
    username = forms.CharField(
        label='Email or Username',
        widget=forms.TextInput(attrs={'placeholder': 'Enter your email or username', 'class': 'form-control', 'autofocus': True})
    )
    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={'placeholder': 'Enter your password', 'class': 'form-control'})
    )


class StudentProfileForm(forms.ModelForm):
    # Fields from the User model
    first_name = forms.CharField(max_length=150, required=False)
    last_name  = forms.CharField(max_length=150, required=False)
    email      = forms.EmailField(required=True)

    class Meta:
        model  = StudentProfile
        fields = ['avatar', 'bio', 'date_of_birth', 'phone_number']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'bio': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user')
        super().__init__(*args, **kwargs)
        self.fields['first_name'].initial = self.user.first_name
        self.fields['last_name'].initial  = self.user.last_name
        self.fields['email'].initial      = self.user.email

    def save(self, commit=True):
        profile = super().save(commit=False)
        self.user.first_name = self.cleaned_data['first_name']
        self.user.last_name  = self.cleaned_data['last_name']
        self.user.email      = self.cleaned_data['email']
        if commit:
            self.user.save()
            profile.save()
        return profile


class InstructorProfileForm(forms.ModelForm):
    first_name = forms.CharField(max_length=150, required=False)
    last_name  = forms.CharField(max_length=150, required=False)
    email      = forms.EmailField(required=True)

    class Meta:
        model  = InstructorProfile
        fields = ['avatar', 'bio', 'expertise', 'website', 'linkedin', 'years_of_experience']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user')
        super().__init__(*args, **kwargs)
        self.fields['first_name'].initial = self.user.first_name
        self.fields['last_name'].initial  = self.user.last_name
        self.fields['email'].initial      = self.user.email

    def save(self, commit=True):
        profile = super().save(commit=False)
        self.user.first_name = self.cleaned_data['first_name']
        self.user.last_name  = self.cleaned_data['last_name']
        self.user.email      = self.cleaned_data['email']
        if commit:
            self.user.save()
            profile.save()
        return profile


class ChangePasswordForm(PasswordChangeForm):
    old_password = forms.CharField(
        label='Current Password',
        widget=forms.PasswordInput(attrs={'placeholder': 'Current password'})
    )
    new_password1 = forms.CharField(
        label='New Password',
        widget=forms.PasswordInput(attrs={'placeholder': 'New password'})
    )
    new_password2 = forms.CharField(
        label='Confirm New Password',
        widget=forms.PasswordInput(attrs={'placeholder': 'Confirm new password'})
    )

