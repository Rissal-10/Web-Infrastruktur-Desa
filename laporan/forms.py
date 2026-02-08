from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User as DjangoUser
from .models import User

class LoginForm(forms.Form): #untuk menampilkan nama laporan ENCAPSULATION
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Username'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        })
    )

class RegisterForm(UserCreationForm): # Model Constructor
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Email'
        })
    )
    nama = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Nama Lengkap'
        })
    )
    no_telp = forms.CharField(
        max_length=15,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Nomor Telepon'
        })
    )
    alamat = forms.CharField(
        max_length=200,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Alamat',
            'rows': 3
        })
    )
    
    class Meta:
        model = DjangoUser
        fields = ('username', 'email', 'password1', 'password2')
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs['class'] = 'form-control'
        self.fields['username'].widget.attrs['placeholder'] = 'Username'
        self.fields['password1'].widget.attrs['class'] = 'form-control'
        self.fields['password1'].widget.attrs['placeholder'] = 'Password'
        self.fields['password2'].widget.attrs['class'] = 'form-control'
        self.fields['password2'].widget.attrs['placeholder'] = 'Konfirmasi Password'
    
    def save(self, commit=True):
        django_user = super().save(commit=False)
        django_user.email = self.cleaned_data['email']
        
        if commit:
            django_user.save()
            # Buat user aplikasi
            import uuid
            user_app = User.objects.create(
                id=f"USER{str(uuid.uuid4())[:8].upper()}",
                nama=self.cleaned_data['nama'],
                email=self.cleaned_data['email'],
                noTelp=self.cleaned_data['no_telp'],
                alamat=self.cleaned_data['alamat']
            )
        
        return django_user