from django.db import models

class Article(models.Model):
    CONTENT_TYPES = [
        ('article', 'Artikel'),     # dengan referensi
        ('info', 'Informasi'),      # tanpa referensi
    ]

    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    author = models.CharField(max_length=120, blank=True, default='')  # nama penulis
    summary = models.TextField()  # Ringkasan untuk preview
    content_type = models.CharField(max_length=20, choices=CONTENT_TYPES, default='article')
    # content = daftar blok terstruktur, mis:
    # [{"type": "h2", "text": "Judul"}, {"type": "paragraph", "text": "isi ...[1]"}]
    content = models.JSONField(default=list)
    # references = daftar string sumber, nomornya = urutan (index + 1)
    references = models.JSONField(default=list, blank=True)
    image = models.ImageField(upload_to='research_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title