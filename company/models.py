from django.db import models

class CompanyActivity(models.Model):
    TYPE_CHOICES = (
        ('activity', 'Our Activities (Company)'),
        ('community', 'Community Hub (Events)'),
    )
    activity_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='activity')
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='activities/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    link = models.URLField(max_length=500, blank=True, null=True, help_text="Tautan tujuan (opsional)")

    def __str__(self):
        return f"[{self.get_activity_type_display()}] {self.title}"

# Tabel untuk menyimpan kesimpulan manual yang kamu ketik
class SurveySummary(models.Model):
    urutan = models.IntegerField(default=1, help_text="Urutan tampil di dashboard")
    judul = models.CharField(max_length=200, help_text="Contoh: Nafsu Makan Naik")
    konten = models.TextField(help_text="Isi teks kesimpulan")

    class Meta:
        ordering = ['urutan']

    def __str__(self):
        return self.judul

# Tabel Data Mentah Survei (Sesuai kolom CSV kamu)
class SurveyResponse(models.Model):
    tanggal = models.CharField(max_length=100, blank=True, null=True)
    year = models.CharField(max_length=50, blank=True, null=True)
    nama_moms = models.CharField(max_length=255, blank=True, null=True)
    nomor_hp = models.CharField(max_length=100, blank=True, null=True)
    usia_mom = models.CharField(max_length=100, blank=True, null=True)
    usia_anak = models.CharField(max_length=100, blank=True, null=True)
    provinsi = models.CharField(max_length=255, blank=True, null=True)
    pekerjaan = models.CharField(max_length=255, blank=True, null=True)
    pendapatan = models.CharField(max_length=255, blank=True, null=True)
    produk_pernah_dibeli = models.TextField(blank=True, null=True)
    meat_mix = models.CharField(max_length=100, blank=True, null=True)
    potamix = models.CharField(max_length=100, blank=True, null=True)
    asi_joy = models.CharField(max_length=100, blank=True, null=True)
    lama_pakai = models.CharField(max_length=100, blank=True, null=True)
    jml_beli = models.CharField(max_length=100, blank=True, null=True)
    nafsu_makan = models.CharField(max_length=100, blank=True, null=True)
    daya_tahan = models.CharField(max_length=100, blank=True, null=True)
    bb_naik = models.CharField(max_length=100, blank=True, null=True)
    lebih_aktif = models.CharField(max_length=100, blank=True, null=True)
    masih_pakai = models.CharField(max_length=100, blank=True, null=True)
    rekomendasikan = models.CharField(max_length=100, blank=True, null=True)
    reko_ke = models.TextField(blank=True, null=True)
    reko_teman = models.CharField(max_length=100, blank=True, null=True)
    reko_keluarga = models.CharField(max_length=100, blank=True, null=True)
    reko_komunitas = models.CharField(max_length=100, blank=True, null=True)
    belum_reko = models.CharField(max_length=100, blank=True, null=True)
    reko_other = models.CharField(max_length=255, blank=True, null=True)
    sumber_info = models.TextField(blank=True, null=True)
    info_sosmed = models.CharField(max_length=100, blank=True, null=True)
    info_ecom = models.CharField(max_length=100, blank=True, null=True)
    info_wom = models.CharField(max_length=100, blank=True, null=True)
    info_influencer = models.CharField(max_length=100, blank=True, null=True)
    info_offline = models.CharField(max_length=100, blank=True, null=True)  
    info_other = models.CharField(max_length=255, blank=True, null=True)
    toko_favorit = models.CharField(max_length=255, blank=True, null=True)
    beli_di = models.CharField(max_length=255, blank=True, null=True)
    tier_kota = models.CharField(max_length=100, blank=True, null=True)
    
    def __str__(self):
        return f"Responden: {self.nama_moms or 'Anonim'} - {self.provinsi or 'Unknown'}"
    
    
class HeroSlide(models.Model):
    title = models.CharField(max_length=200, help_text="Judul besar banner")
    description = models.TextField(help_text="Deskripsi di bawah judul")
    badge_text = models.CharField(max_length=50, default="Highlight", help_text="Teks kecil di atas judul (cth: Promo Spesial)")
    button_text = models.CharField(max_length=50, default="Beli Sekarang")
    button_link = models.CharField(max_length=200, default="/products", help_text="Link tujuan saat tombol diklik")
    image = models.ImageField(upload_to='hero_banners/')
    is_active = models.BooleanField(default=True, help_text="Centang untuk menampilkan di website")
    order = models.IntegerField(default=1, help_text="Urutan tampil (1 paling awal)")

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title
    
class ParentsLove(models.Model):
    parent_name = models.CharField(max_length=100, help_text="Nama Ibu/Ayah (Cth: Sarah M.)")
    story = models.TextField(help_text="Cerita atau milestone anak")
    image = models.ImageField(upload_to='parents_love/', blank=True, null=True, help_text="Foto avatar/profil")
    ig_handle = models.CharField(max_length=100, blank=True, null=True, help_text="Cth: @bunda_sarah")
    rating = models.IntegerField(default=5) # Disiapkan kalau butuh bintang di UI
    is_active = models.BooleanField(default=True, help_text="Tampilkan di Community Hub")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Cerita dari {self.parent_name}"
    
class SurveyHighlight(models.Model):
    value = models.CharField(max_length=50, help_text="Angka menonjol. Cth: 98%, 9/10, 100%")
    label = models.CharField(max_length=150, help_text="Judul singkat. Cth: Anak Lebih Lahap")
    description = models.TextField(help_text="Penjelasan detail di bawahnya")
    order = models.IntegerField(default=1, help_text="Urutan tampil dari kiri ke kanan")
    is_active = models.BooleanField(default=True, help_text="Tampilkan di beranda?")

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.value} - {self.label}"
    
class ContactMessage(models.Model):
    name = models.CharField(max_length=255, verbose_name="Nama Lengkap")
    email = models.EmailField(verbose_name="Alamat Email")
    message = models.TextField(verbose_name="Isi Pesan")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pesan dari {self.name} ({self.email})"