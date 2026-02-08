
from django.shortcuts import redirect
from django.contrib import messages
from functools import wraps



def login_required_custom(view_func):
    """Decorator untuk memastikan user sudah login"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.warning(request, 'Silakan login terlebih dahulu!')
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return wrapper

def petugas_required(view_func):
    """Decorator untuk memastikan user adalah petugas"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.warning(request, 'Silakan login terlebih dahulu!')
            return redirect('login')
        
        # Cek apakah user memiliki profile petugas
        try:
            if not hasattr(request.user, 'profile_petugas'):
                messages.error(request, 'Anda tidak memiliki akses ke halaman ini!')
                return redirect('dashboard')
        except:
            messages.error(request, 'Anda tidak memiliki akses ke halaman ini!')
            return redirect('dashboard')
        
        return view_func(request, *args, **kwargs)
    return wrapper

def masyarakat_required(view_func):
    """Decorator untuk memastikan user adalah masyarakat"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.warning(request, 'Silakan login terlebih dahulu!')
            return redirect('login')
        
        # Cek apakah user memiliki profile masyarakat
        try:
            if not hasattr(request.user, 'profile_masyarakat'):
                messages.error(request, 'Anda tidak memiliki akses ke halaman ini!')
                return redirect('petugas_dashboard')
        except:
            messages.error(request, 'Anda tidak memiliki akses ke halaman ini!')
            return redirect('petugas_dashboard')
        
        return view_func(request, *args, **kwargs)
    return wrapper