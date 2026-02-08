from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View
from .models import *
import json
from datetime import datetime
from .decorators import login_required_custom, petugas_required, masyarakat_required

@login_required_custom
def dashboard(request):
    """Dashboard utama"""
    total_laporan = Laporan.objects.count()
    laporan_pending = Laporan.objects.filter(status=StatusLaporan.MENUNGGU_VERIFIKASI).count()
    laporan_selesai = Laporan.objects.filter(status=StatusLaporan.SELESAI).count()
    
    context = {
        'total_laporan': total_laporan,
        'laporan_pending': laporan_pending,
        'laporan_selesai': laporan_selesai,
        'recent_laporan': Laporan.objects.all().order_by('-tanggalLapor')[:5]
    }
    return render(request, 'dashboard.html', context)

@login_required_custom
def buat_laporan(request):
    """Form untuk membuat laporan baru"""
    if request.method == 'POST':
        try:
            # Generate ID laporan
            import uuid
            id_laporan = f"LAP{str(uuid.uuid4())[:8].upper()}"
            
            # Ambil data user (untuk demo, gunakan user pertama)
            user = User.objects.first()
            if not user:
                # Buat user dummy jika belum ada
                user = User.objects.create(
                    id="USER001",
                    nama="User Demo",
                    email="demo@example.com",
                    noTelp="081234567890",
                    alamat="Jakarta"
                )
            
            laporan = Laporan.objects.create(  # Model Constructor dan encapsulation
                idLaporan=id_laporan,
                judulLaporan=request.POST.get('judul'),
                deskripsi=request.POST.get('deskripsi'),
                lokasi=request.POST.get('lokasi'),
                pelapor=user
            )
            
            if 'foto' in request.FILES:
                laporan.foto = request.FILES['foto']
                laporan.save()
            
            messages.success(request, f'Laporan berhasil dibuat dengan ID: {id_laporan}')
            return redirect('daftar_laporan')
            
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    
    return render(request, 'buat_laporan.html')


@login_required_custom
def daftar_laporan(request):
    """Menampilkan daftar semua laporan"""
    laporan_list = Laporan.objects.all().order_by('-tanggalLapor')
    
    # Filter berdasarkan status jika ada
    status_filter = request.GET.get('status')
    if status_filter:
        laporan_list = laporan_list.filter(status=status_filter)
    
    context = {
        'laporan_list': laporan_list,
        'status_choices': StatusLaporan.choices,
        'selected_status': status_filter
    }
    return render(request, 'daftar_laporan.html', context)

def detail_laporan(request, id_laporan):
    """Detail laporan"""
    laporan = get_object_or_404(Laporan, idLaporan=id_laporan)
    
    context = {
        'laporan': laporan,
        'status_choices': StatusLaporan.choices
    }
    return render(request, 'detail_laporan.html', context)

@csrf_exempt
def update_status_laporan(request, id_laporan):
    """Update status laporan via AJAX"""
    if request.method == 'POST':
        try:
            laporan = get_object_or_404(Laporan, idLaporan=id_laporan)
            data = json.loads(request.body)
            new_status = data.get('status')
            
            if new_status in [choice[0] for choice in StatusLaporan.choices]:
                laporan.updateStatus(new_status)
                
                # Buat notifikasi
                import uuid
                notifikasi = Notifikasi.objects.create(
                    idNotifikasi=f"NOT{str(uuid.uuid4())[:8].upper()}",
                    judul=f"Status Laporan Diperbarui",
                    isi=f"Status laporan '{laporan.judulLaporan}' telah diperbarui menjadi {new_status}"
                )
                
                return JsonResponse({
                    'success': True,
                    'message': 'Status berhasil diperbarui',
                    'new_status': new_status
                })
            else:
                return JsonResponse({
                    'success': False,
                    'message': 'Status tidak valid'
                })
                
        except Exception as e:
            return JsonResponse({
                'success': False,
                'message': str(e)
            })
    
    return JsonResponse({'success': False, 'message': 'Method not allowed'})


@login_required_custom
def verifikasi_laporan(request):
    """Halaman verifikasi untuk dinas terkait"""
    laporan_pending = Laporan.objects.filter(
        status=StatusLaporan.MENUNGGU_VERIFIKASI
    ).order_by('-tanggalLapor')
    
    context = {
        'laporan_pending': laporan_pending
    }
    return render(request, 'verifikasi_laporan.html', context)

@csrf_exempt
def proses_verifikasi(request, id_laporan):
    """Proses verifikasi laporan"""
    if request.method == 'POST':
        try:
            laporan = get_object_or_404(Laporan, idLaporan=id_laporan)
            data = json.loads(request.body)
            action = data.get('action')  # 'approve' atau 'reject'
            
            if action == 'approve':
                laporan.updateStatus(StatusLaporan.DIVERIFIKASI)
                message = 'Laporan berhasil diverifikasi'
            elif action == 'reject':
                laporan.updateStatus(StatusLaporan.DITOLAK)
                message = 'Laporan ditolak'
            else:
                return JsonResponse({
                    'success': False,
                    'message': 'Action tidak valid'
                })
            
            # Buat notifikasi
            import uuid
            notifikasi = Notifikasi.objects.create(
                idNotifikasi=f"NOT{str(uuid.uuid4())[:8].upper()}",
                judul=f"Laporan {action.title()}",
                isi=f"Laporan '{laporan.judulLaporan}' telah {message.lower()}"
            )
            
            return JsonResponse({
                'success': True,
                'message': message
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'message': str(e)
            })
    
    return JsonResponse({'success': False, 'message': 'Method not allowed'})


@login_required_custom
def daftar_notifikasi(request):
    """Daftar notifikasi"""
    notifikasi_list = Notifikasi.objects.all().order_by('-tanggal')
    
    context = {
        'notifikasi_list': notifikasi_list
    }
    return render(request, 'daftar_notifikasi.html', context)

def petugas_dashboard(request):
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


@login_required_custom
def admin_dashboard(request):
    """Dashboard untuk admin/dinas terkait"""
    from .models import DinasTerkait
    
    # Ambil data dinas dari user yang login
    dinas = None
    if hasattr(request.user, 'profile_admin'):
        dinas = request.user.profile_admin
    
    # Statistik
    total_laporan = Laporan.objects.count()
    laporan_pending = Laporan.objects.filter(status=StatusLaporan.MENUNGGU_VERIFIKASI).count()
    laporan_diproses = Laporan.objects.filter(status=StatusLaporan.DALAM_PROSES).count()
    laporan_selesai = Laporan.objects.filter(status=StatusLaporan.SELESAI).count()
    
    # Laporan menunggu verifikasi
    laporan_menunggu = Laporan.objects.filter(
        status=StatusLaporan.MENUNGGU_VERIFIKASI
    ).order_by('-tanggalLapor')[:5]
    
    # Laporan terbaru
    laporan_terbaru = Laporan.objects.all().order_by('-tanggalLapor')[:5]
    
    context = {
        'dinas': dinas,
        'total_laporan': total_laporan,
        'laporan_pending': laporan_pending,
        'laporan_diproses': laporan_diproses,
        'laporan_selesai': laporan_selesai,
        'laporan_menunggu': laporan_menunggu,
        'laporan_terbaru': laporan_terbaru,
    }
    return render(request, 'admin_dashboard.html', context)