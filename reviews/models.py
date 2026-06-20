from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Review(models.Model):
    SOURCE_CHOICES = [
        ('Website', 'Website'),
        ('Shopee', 'Shopee'),
        ('TikTok', 'TikTok'),
    ]

    product = models.ForeignKey('products.Product', on_delete=models.SET_NULL, null=True, blank=True, related_name='reviews')
    user_name = models.CharField(max_length=120)
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField()
    source = models.CharField(max_length=20, choices=SOURCE_CHOICES, default='Website')
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    # --- FIELD BARU UNTUK PARENT'S LOVE ---
    location = models.CharField(max_length=100, blank=True, null=True, help_text="Cth: Jakarta")
    ig_handle = models.CharField(max_length=100, blank=True, null=True, help_text="Cth: @bunda_joy")
    image = models.ImageField(upload_to='reviews/', blank=True, null=True, help_text="Foto profil Ibu/Ayah")

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user_name} - {self.rating} bintang ({self.source})'