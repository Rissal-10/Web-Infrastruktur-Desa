from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class PetugasLapangan(models.Model): # model untuk petugas lapangan
    idPetugas = models.AutoField(primary_key=True)
    nama = models.CharField(max_length=100)
    nip = models.CharField(max_length=20, unique=True)
    jabatan = models.CharField(max_length=50)
    bidangKeahlian = models.CharField(max_length=100)
    django_user = models.OneToOneField('auth.User', on_delete=models.CASCADE, null=True, blank=True, related_name='profile_petugas')
    
    def login(self):
        # Logic for login
        pass
    
    def logout(self):
        # Logic for logout
        pass
    
    def buatLaporanKlasifikasi(self, laporan):
        # Logic to create classification report
        pass
    
    def perbaruiInstruktur(self, laporan):
        # Logic to update instructor
        pass
    
    def perbaruiStatusLaporan(self, laporan, status):
        laporan.status = status
        laporan.save()
    
    def __str__(self): # untuk POLYMORPHISM
        return f"{self.nama} - {self.nip}"

class DinasTerkait(models.Model):
    idPetugas = models.CharField(max_length=20, primary_key=True)
    namaDinas = models.CharField(max_length=100)
    alamatKantor = models.CharField(max_length=200)
    noTelp = models.CharField(max_length=15)
    django_user = models.OneToOneField('auth.User', on_delete=models.CASCADE, null=True, blank=True, related_name='profile_admin')
    
    def login(self):
        pass
    
    def logout(self):
        pass
    
    def verifikasiLaporan(self, laporan):
        # Logic for report verification
        return True
    
    def teruskanLaporanPetugas(self, laporan):
        # Logic to forward report to officer
        pass
    
    def getPetugas(self):
        return PetugasLapangan.objects.all()
    
    def __str__(self):
        return self.namaDinas

class User(models.Model): # User model
    id = models.CharField(max_length=20, primary_key=True)
    nama = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    noTelp = models.CharField(max_length=15)
    alamat = models.CharField(max_length=200)
    django_user = models.OneToOneField('auth.User', on_delete=models.CASCADE, null=True, blank=True, related_name='profile_masyarakat')

    
    def login(self):
        pass
    
    def logout(self):
        pass
    
    def laporanInfrastruktur(self, laporan):
        # Logic to report infrastructure
        pass
    
    def lihatLokasiGeolokasi(self, foto, file):
        # Logic to view geolocation
        pass
    
    def uploadFotoStatusLaporan(self):
        # Logic to upload photo status report
        pass
    
    def terimaNotifikasi(self, notifikasi):
        # Logic to receive notification
        pass
    
    def __str__(self): # untuk POLYMORPHISM
        return self.nama

class StatusLaporan(models.TextChoices):
    MENUNGGU_VERIFIKASI = 'MENUNGGU_VERIFIKASI', 'Menunggu Verifikasi'
    DIVERIFIKASI = 'DIVERIFIKASI', 'Diverifikasi'
    DITOLAK = 'DITOLAK', 'Ditolak'
    DITERUSKAN_KE_PETUGAS = 'DITERUSKAN_KE_PETUGAS', 'Diteruskan ke Petugas'
    DALAM_PROSES = 'DALAM_PROSES', 'Dalam Proses'
    SELESAI = 'SELESAI', 'Selesai'

class Laporan(models.Model):
    idLaporan = models.CharField(max_length=20, primary_key=True)
    judulLaporan = models.CharField(max_length=200)
    deskripsi = models.TextField()
    lokasi = models.CharField(max_length=200)
    foto = models.ImageField(upload_to='laporan_foto/', null=True, blank=True) # bagian abtraksi
    tanggalLapor = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=30, choices=StatusLaporan.choices, default=StatusLaporan.MENUNGGU_VERIFIKASI)
    pelapor = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def tambahFoto(self, foto, file):
        self.foto = foto
        self.save() # untuk menampilkan nama laporan ENCAPSULATION
    
    def updateStatus(self, status): # setter for status
        self.status = status
        self.save()
    
    def getDetailLaporan(self): # getter for detail
        return {
            'id': self.idLaporan,
            'judul': self.judulLaporan,
            'deskripsi': self.deskripsi,
            'lokasi': self.lokasi,
            'tanggal': self.tanggalLapor,
            'status': self.status,
            'pelapor': self.pelapor.nama
        }
    
    def __str__(self): # untuk POLYMORPHISM
        return f"{self.judulLaporan} - {self.status}"

class Notifikasi(models.Model):
    idNotifikasi = models.CharField(max_length=20, primary_key=True)
    judul = models.CharField(max_length=200)
    isi = models.TextField()
    tanggal = models.DateTimeField(default=timezone.now)
    sudahDibaca = models.BooleanField(default=False)
    
    def tandaSudahDibaca(self):
        self.sudahDibaca = True
        self.save()
    
    def getDetailNotifikasi(self):
        return {
            'id': self.idNotifikasi,
            'judul': self.judul,
            'isi': self.isi,
            'tanggal': self.tanggal,
            'sudahDibaca': self.sudahDibaca
        }
    
    def __str__(self): # untuk POLYMORPHISM
        return self.judul

