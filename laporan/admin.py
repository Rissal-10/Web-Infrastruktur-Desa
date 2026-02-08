from django.contrib import admin
from .models import *

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['id', 'nama', 'email', 'noTelp']
    search_fields = ['nama', 'email']

@admin.register(PetugasLapangan)
class PetugasLapanganAdmin(admin.ModelAdmin):
    list_display = ['idPetugas', 'nama', 'nip', 'jabatan']
    search_fields = ['nama', 'nip']

@admin.register(DinasTerkait)
class DinasTerkaitAdmin(admin.ModelAdmin):
    list_display = ['idPetugas', 'namaDinas', 'alamatKantor']
    search_fields = ['namaDinas']

@admin.register(Laporan)
class LaporanAdmin(admin.ModelAdmin):
    list_display = ['idLaporan', 'judulLaporan', 'lokasi', 'status', 'tanggalLapor']
    list_filter = ['status', 'tanggalLapor']
    search_fields = ['judulLaporan', 'lokasi']
    readonly_fields = ['tanggalLapor']

@admin.register(Notifikasi)
class NotifikasiAdmin(admin.ModelAdmin):
    list_display = ['idNotifikasi', 'judul', 'tanggal', 'sudahDibaca']
    list_filter = ['sudahDibaca', 'tanggal']
    search_fields = ['judul']