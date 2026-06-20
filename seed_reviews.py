import os
import django

# Pastikan setting module sesuai dengan nama folder settings project-mu
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_joy.settings') 
django.setup()

# Baru setelah itu import model-mu
from products.models import Product
from reviews.models import Review

product = Product.objects.first()
if not product:
    print("Belum ada Product di database. Tambahkan produk dulu lewat /admin lalu jalankan lagi.")
else:
    data = [
        # (nama, rating, komentar, sumber, is_approved)
        ("Dina Marlina", 5, "Anak saya jadi lahap makan MPASI-nya. Teksturnya pas!", "Website", True),
        ("Rara_mom",     5, "Packaging rapi, anak suka rasanya. Repeat order!",       "Website", True),
        ("ibu_bayu",     4, "Bagus, semoga nanti ada varian rasa lain.",              "Website", False),
        ("rin***",       5, "Pengiriman cepat, kualitas oke banget.",                 "Shopee",  True),
        ("dewi_s***",    4, "Sesuai deskripsi, anak doyan.",                          "Shopee",  True),
        ("bud***",       5, "Mantap, langganan terus di sini.",                       "Shopee",  False),
        ("mama.kayla",   5, "Viral di FYP emang seenak itu! Recommended.",            "TikTok",  True),
        ("parentingid",  4, "Worth it buat MPASI harian si kecil.",                   "TikTok",  True),
        ("ayah.sigap",   3, "Lumayan, tapi agak manis menurutku.",                    "TikTok",  False),
    ]
    for name, rating, comment, source, approved in data:
        Review.objects.create(product=product, user_name=name, rating=rating,
                              comment=comment, source=source, is_approved=approved)
    print(f"{len(data)} review dibuat untuk produk: {product}")
    print(f"Approved: {Review.objects.filter(is_approved=True).count()} | "
          f"Pending: {Review.objects.filter(is_approved=False).count()}")