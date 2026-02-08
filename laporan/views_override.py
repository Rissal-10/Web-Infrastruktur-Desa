from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import *
from .decorators import login_required_custom, masyarakat_required, petugas_required
import json
import uuid

# Views untuk MASYARAKAT
@login_required_custom
def dashboard_masyarakat(request):
    """Dashboard untuk masyarakat"""
    try:
        user_profile = request.user.profile_masyarakat
        
        # Hitung laporan milik user yang login
        total_laporan = Laporan.objects.filter(pelapor=user_profile).count()
        laporan_pending = Laporan.objects.filter(
            pelapor=user_profile,
            status=StatusLaporan.MENUNGGU_VERIFIKASI
        ).count()
        laporan_selesai = Laporan.objects.filter(
            pelapor=user_profile,
            status=StatusLaporan.SELESAI
        ).count()
        recent_laporan = Laporan.objects.filter(
            pelapor=user_profile
        ).order_by('-tanggalLapor')[:5]
    except:
        total_laporan = 0
        laporan_pending = 0
        laporan_selesai = 0
        recent_laporan = []
    
    context = {
        'total_laporan': total_laporan,
        'laporan_pending': laporan_pending,
        'laporan_selesai': laporan_selesai,
        'recent_laporan': recent_laporan
    }
    return render(request, 'dashboard.html', context)

# Buat Masyarakat 
@login_required_custom
def buat_laporan_new(request):
    """Form untuk membuat laporan baru dengan user yang login"""
    if request.method == 'POST':
        try:
            # Generate ID laporan
            id_laporan = f"LAP{str(uuid.uuid4())[:8].upper()}"
            
            # Ambil user profile dari relasi OneToOne
            user_profile = request.user.profile_masyarakat
            
            laporan = Laporan.objects.create(
                idLaporan=id_laporan,
                judulLaporan=request.POST.get('judul'),
                deskripsi=request.POST.get('deskripsi'),
                lokasi=request.POST.get('lokasi'),
                pelapor=user_profile
            )
            
            if 'foto' in request.FILES:
                laporan.foto = request.FILES['foto']
                laporan.save()
            
            messages.success(request, f'Laporan berhasil dibuat dengan ID: {id_laporan}')
            return redirect('dashboard')
            
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    
    return render(request, 'buat_laporan.html')

@login_required_custom
def daftar_notifikasi_all(request):
    """Daftar notifikasi untuk user yang login"""
    try:
        if hasattr(request.user, 'profile_masyarakat'):
            user_profile = request.user.profile_masyarakat
            notifikasi_list = Notifikasi.objects.filter(
                penerima=user_profile
            ).order_by('-tanggal')
        else:
            notifikasi_list = []
    except:
        notifikasi_list = []
    
    context = {
        'notifikasi_list': notifikasi_list
    }
    return render(request, 'daftar_notifikasi.html', context)

# Views untuk PETUGAS
@login_required_custom
@petugas_required
def daftar_laporan_petugas(request):
    """Daftar laporan untuk petugas"""
    laporan_list = Laporan.objects.all().order_by('-tanggalLapor')
    
    status_filter = request.GET.get('status')
    if status_filter:
        laporan_list = laporan_list.filter(status=status_filter)
    
    context = {
        'laporan_list': laporan_list,
        'status_choices': StatusLaporan.choices,
        'selected_status': status_filter
    }
    return render(request, 'daftar_laporan.html', context)

@login_required_custom
@petugas_required
def verifikasi_laporan_petugas(request):
    """Halaman verifikasi untuk petugas"""
    laporan_pending = Laporan.objects.filter(
        status=StatusLaporan.MENUNGGU_VERIFIKASI
    ).order_by('-tanggalLapor')
    
    context = {
        'laporan_pending': laporan_pending
    }
    return render(request, 'verifikasi_laporan.html', context)

@login_required_custom
@petugas_required
def petugas_dashboard_new(request):
    """Dashboard untuk petugas lapangan"""
    laporan_diverifikasi = Laporan.objects.filter(
        status=StatusLaporan.DIVERIFIKASI
    ).order_by('-tanggalLapor')
    
    laporan_dalam_proses = Laporan.objects.filter(
        status=StatusLaporan.DALAM_PROSES
    ).order_by('-tanggalLapor')
    
    context = {
        'laporan_diverifikasi': laporan_diverifikasi,
        'laporan_dalam_proses': laporan_dalam_proses
    }
    return render(request, 'petugas_dashboard.html', context)

# Detail laporan bisa diakses semua role
@login_required_custom
def detail_laporan_new(request, id_laporan):
    """Detail laporan - bisa diakses semua role"""
    laporan = get_object_or_404(Laporan, idLaporan=id_laporan)
    
    # Cek apakah user adalah petugas atau pemilik laporan
    is_petugas = hasattr(request.user, 'profile_petugas')
    is_owner = False
    
    try:
        if hasattr(request.user, 'profile_masyarakat'):
            user_profile = request.user.profile_masyarakat
            is_owner = laporan.pelapor == user_profile
    except:
        pass
    
    context = {
        'laporan': laporan,
        'status_choices': StatusLaporan.choices,
        'can_update_status': is_petugas,  # Hanya petugas bisa update status
        'is_owner': is_owner
    }
    return render(request, 'detail_laporan.html', context)

def get_user_profile(django_user):
    """Helper function untuk mendapatkan user profile"""
    if django_user.is_authenticated:
        try:
            if hasattr(django_user, 'profile_masyarakat'):
                return django_user.profile_masyarakat
            elif hasattr(django_user, 'profile_petugas'):
                return None  # Petugas tidak punya User profile
        except:
            pass
    return None