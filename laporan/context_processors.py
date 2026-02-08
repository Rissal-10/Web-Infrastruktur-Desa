# laporan/context_processors.py
from .models import DinasTerkait, PetugasLapangan, User

def user_role(request):
    """Context processor untuk menentukan role user"""
    context = {
        'is_admin': False,
        'is_petugas': False,
        'is_masyarakat': False,
        'user_role': None,
    }
    
    if request.user.is_authenticated:
        # Cek apakah user adalah admin/dinas
        if DinasTerkait.objects.filter(django_user=request.user).exists():
            context['is_admin'] = True
            context['user_role'] = 'admin'
        # Cek apakah user adalah petugas
        elif PetugasLapangan.objects.filter(django_user=request.user).exists():
            context['is_petugas'] = True
            context['user_role'] = 'petugas'
        # Default masyarakat
        else:
            context['is_masyarakat'] = True
            context['user_role'] = 'masyarakat'
    
    return context
