from django import forms  # replace with your actual model name
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.hashers import make_password
from .models import *


class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control form-control-sm',
            'placeholder': 'Email',
            'required': True
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control form-control-sm',
            'placeholder': 'Password',
            'required': True
        })
    )





#adding
class CustomUserForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2']

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email:
            qs = User.objects.filter(email=email)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise forms.ValidationError("A user with this email already exists.")
        return email


#editing
class UserEditForm(forms.ModelForm):
    password = forms.CharField(
        label='New Password',
        widget=forms.PasswordInput,
        required=False,  # leave blank if not changing
        help_text='Leave blank if you don’t want to change the password.'
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password', 'is_active', 'is_staff']

    def clean_username(self):
        username = self.cleaned_data.get('username')
        qs = User.objects.filter(username=username)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)  # ✅ exclude current user
        if qs.exists():
            raise forms.ValidationError("A user with this username already exists.")
        return username





    def clean_email(self):
        email = self.cleaned_data.get('email')
        qs = User.objects.filter(email=email)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError("A user with this email already exists.")
        return email

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if password:
            return make_password(password)  # hash it!
        return self.instance.password  # keep current password if left blank





class AcademicQualificationForm(forms.ModelForm):
    class Meta:
        model = AcademicQualification
        exclude = ['user']  # We'll set user in the view, not the form
        widgets = {
            'instituition_name': forms.TextInput(attrs={'class': 'form-control'}),
            'admno': forms.TextInput(attrs={'class': 'form-control'}),
            'area_of_study': forms.TextInput(attrs={'class': 'form-control'}),
            'specialization': forms.TextInput(attrs={'class': 'form-control'}),
            'award': forms.TextInput(attrs={'class': 'form-control'}),
            'course': forms.TextInput(attrs={'class': 'form-control'}),
            'grade': forms.TextInput(attrs={'class': 'form-control'}),
            'examiner': forms.TextInput(attrs={'class': 'form-control'}),
            'certificate_no': forms.TextInput(attrs={'class': 'form-control'}),
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'graduation_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }
        
class EmploymentDetailForm(forms.ModelForm):
    class Meta:
        model = EmploymentDetail
        fields = '__all__'


class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = '__all__'

class OtherCourseForm(forms.ModelForm):
    class Meta:
        model = OtherCourse
        fields = '__all__'

class PersonalInfoForm(forms.ModelForm):
    class Meta:
        model = PersonalInfo
        fields = '__all__'

class ProfessionalBodyForm(forms.ModelForm):
    class Meta:
        model = ProfessionalBody
        fields = '__all__'

class RefereeForm(forms.ModelForm):
    class Meta:
        model = Referee
        fields = '__all__'

class RegistrationMembershipForm(forms.ModelForm):
    class Meta:
        model = RegistrationMembership
        fields = '__all__'

class SettingForm(forms.ModelForm):
    class Meta:
        model = Setting
        fields = '__all__'

class StatusForm(forms.ModelForm):
    class Meta:
        model = Status
        fields = '__all__'

class UserForm(forms.ModelForm):
    class Meta:
        model = CustomUser  # Replace with your correct User model class
        fields = '__all__'


