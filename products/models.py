from django.db import models
from django.core.files.uploadedfile import InMemoryUploadedFile
from PIL import Image
from io import BytesIO
import sys
import os

class Product(models.Model):
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    tag = models.CharField(max_length=50, blank=True, null=True)
    tag_style = models.CharField(max_length=100, blank=True, null=True)
    image = models.ImageField(upload_to='product_images/', null=True, blank=True)
    description = models.TextField()
    nutrition_info = models.TextField(blank=True, null=True)
    fun_facts = models.TextField(blank=True, null=True)
    
    # --- 2 KOLOM BARU ---
    serving_size = models.CharField(max_length=200, blank=True, null=True)
    age_recommendation = models.CharField(max_length=50, blank=True, null=True)
    # --------------------
    
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if self.image:
            img = Image.open(self.image)
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
            max_size = (1080, 1080)
            img.thumbnail(max_size, Image.Resampling.LANCZOS)
            output = BytesIO()
            img.save(output, format='WEBP', quality=90)
            output.seek(0)
            original_filename = os.path.splitext(self.image.name)[0]
            new_filename = f"{original_filename}.webp"
            self.image = InMemoryUploadedFile(
                output, 'ImageField', new_filename, 'image/webp', sys.getsizeof(output), None
            )
        super(Product, self).save(*args, **kwargs)
        
class MonthlyPerformance(models.Model):
    month = models.DateField(unique=True, help_text="Gunakan format YYYY-MM-01 (contoh: 2026-06-01 untuk Juni 2026)")
    page_views = models.PositiveIntegerField(default=0, help_text="Jumlah kunjungan halaman organik")
    outbound_clicks = models.PositiveIntegerField(default=0, help_text="Jumlah klik tombol menuju Shopee/TikTok")
    
    def __str__(self):
        return self.month.strftime("%B %Y")