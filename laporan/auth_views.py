# laporan/auth_views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User as DjangoUser
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import User, PetugasLapangan, DinasTerkait
from .forms import LoginForm
import uuid

def user_login(request):
    """View untuk login"""
    if request.user.is_authenticated:
        # Cek role berdasarkan relasi OneToOne
        try:
            # Cek apakah user adalah admin/dinas
            dinas = DinasTerkait.objects.filter(django_user=request.user).first()
            if dinas:
                return redirect('admin_dashboard')
            
            # Cek apakah user adalah petugas
            petugas = PetugasLapangan.objects.filter(django_user=request.user).first()
            if petugas:
                return redirect('petugas_dashboard')
            
            # Default ke dashboard masyarakat
            return redirect('dashboard')
        except:
            return redirect('dashboard')
    
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, 'Login berhasil!')
                
                # Redirect berdasarkan role
                try:
                    # Cek apakah user adalah admin/dinas
                    dinas = DinasTerkait.objects.filter(django_user=user).first()
                    if dinas:
                        return redirect('admin_dashboard')
                    
                    # Cek apakah user adalah petugas
                    petugas = PetugasLapangan.objects.filter(django_user=user).first()
                    if petugas:
                        return redirect('petugas_dashboard')
                    
                    # Default ke dashboard masyarakat
                    return redirect('dashboard')
                except:
                    return redirect('dashboard')
            else:
                messages.error(request, 'Username atau password salah!')
    else:
        form = LoginForm()
    
    return render(request, 'login.html', {'form': form})

def user_logout(request):
    """View untuk logout"""
    logout(request)
    messages.success(request, 'Logout berhasil!')
    return redirect('login')

def user_register(request):
    """View untuk registrasi dengan pilihan role"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        # Ambil data dari form
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        nama = request.POST.get('nama')
        no_telp = request.POST.get('no_telp')
        alamat = request.POST.get('alamat')
        role = request.POST.get('role')  # 'masyarakat' atau 'petugas'
        
        # Validasi password
        if password1 != password2:
            messages.error(request, 'Password tidak sama!')
            return redirect('register')
        
        # Cek username sudah ada atau belum
        if DjangoUser.objects.filter(username=username).exists():
            messages.error(request, 'Username sudah digunakan!')
            return redirect('register')
        
        try:
            # Buat Django User
            django_user = DjangoUser.objects.create_user(
                username=username,
                email=email,
                password=password1,
                first_name=nama  # Simpan nama di first_name
            )
            
            if role == 'masyarakat':
                # Buat User aplikasi untuk masyarakat
                user_app = User.objects.create(
                    id=f"USER{str(uuid.uuid4())[:8].upper()}",
                    nama=nama,
                    email=email,
                    noTelp=no_telp,
                    alamat=alamat,
                    django_user=django_user  # Hubungkan dengan django user
                )
                
            elif role == 'petugas':
                # Untuk petugas, butuh data tambahan
                nip = request.POST.get('nip')
                jabatan = request.POST.get('jabatan')
                bidang_keahlian = request.POST.get('bidang_keahlian')
                
                petugas = PetugasLapangan.objects.create(
                    nama=nama,
                    nip=nip,
                    jabatan=jabatan,
                    bidangKeahlian=bidang_keahlian,
                    django_user=django_user  # Hubungkan dengan django user
                )
            
            elif role == 'admin':
                # Untuk admin/dinas terkait
                nama_dinas = request.POST.get('nama_dinas')
                alamat_kantor = request.POST.get('alamat_kantor')
                
                admin = DinasTerkait.objects.create(
                    idPetugas=f"ADMIN{str(uuid.uuid4())[:6].upper()}",
                    namaDinas=nama_dinas,
                    alamatKantor=alamat_kantor,
                    noTelp=no_telp,
                    django_user=django_user  # Hubungkan dengan django user
                )
            
            messages.success(request, 'Registrasi berhasil! Silakan login.')
            return redirect('login')
            
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
            # Hapus user jika error
            if 'django_user' in locals():
                django_user.delete()
    
    return render(request, 'register.html')