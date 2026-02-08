from django.urls import path
from . import views
from . import auth_views
from . import views_override


urlpatterns = [
    # Auth URLs
    path('login/', auth_views.user_login, name='login'),
    path('logout/', auth_views.user_logout, name='logout'),
    path('register/', auth_views.user_register, name='register'),
    
    # Dashboard - menggunakan view berbeda per role
    path('', views_override.dashboard_masyarakat, name='dashboard'),
    
    # URLs untuk MASYARAKAT
    path('laporan/buat/', views_override.buat_laporan_new, name='buat_laporan'),
    
    # URLs untuk PETUGAS
    path('laporan/', views_override.daftar_laporan_petugas, name='daftar_laporan'),
    path('verifikasi/', views_override.verifikasi_laporan_petugas, name='verifikasi_laporan'),
    path('petugas_dashboard/', views.petugas_dashboard, name='petugas_dashboard'),
    
    # URLs untuk ADMIN/DINAS
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    
    # URLs untuk SEMUA ROLE
    path('notifikasi/', views_override.daftar_notifikasi_all, name='daftar_notifikasi'),
    path('laporan/<str:id_laporan>/', views_override.detail_laporan_new, name='detail_laporan'),
    
    # AJAX endpoints (tetap gunakan views lama karena sudah csrf_exempt)
    path('laporan/<str:id_laporan>/update-status/', views.update_status_laporan, name='update_status_laporan'),
    path('verifikasi/<str:id_laporan>/proses/', views.proses_verifikasi, name='proses_verifikasi'),
]