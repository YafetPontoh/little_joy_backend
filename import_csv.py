import os
import django
import csv

# Ganti 'backend_joy.settings' sesuai dengan nama folder konfigurasi utamamu
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_joy.settings') 
django.setup()

from company.models import SurveyResponse

def run():
    file_path = 'data_survey.csv'
    
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' tidak ditemukan. Pastikan file ada di folder yang sama dengan script ini.")
        return

    with open(file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        count = 0
        
        # Bersihkan data lama opsional (Hapus tanda # di bawah jika mau replace data setiap import)
        # SurveyResponse.objects.all().delete() 
        
        for row in reader:
            SurveyResponse.objects.create(
                tanggal=row.get('Tanggal'),
                year=row.get('Year'),
                nama_moms=row.get('Nama Moms'),
                nomor_hp=row.get('Nomor HP'),
                usia_mom=row.get('Usia Mom'),
                usia_anak=row.get('Usia Anak'),
                provinsi=row.get('Provinsi'),
                pekerjaan=row.get('Pekerjaan'),
                pendapatan=row.get('Pendapatan'),
                produk_pernah_dibeli=row.get('Produk Pernah Dibeli'),
                meat_mix=row.get('Meat Mix'),
                potamix=row.get('Potamix'),
                asi_joy=row.get('ASI Joy'),
                lama_pakai=row.get('Lama Pakai'),
                jml_beli=row.get('Jml Beli'),
                nafsu_makan=row.get('Nafsu Makan'),
                daya_tahan=row.get('Daya Tahan'),
                bb_naik=row.get('BB Naik'),
                lebih_aktif=row.get('Lebih Aktif'),
                masih_pakai=row.get('Masih Pakai'),
                rekomendasikan=row.get('Rekomendasikan'),
                reko_ke=row.get('Reko Ke'),
                reko_teman=row.get('Reko: Teman'),
                reko_keluarga=row.get('Reko: Keluarga'),
                reko_komunitas=row.get('Reko: Komunitas'),
                belum_reko=row.get('Belum Reko'),
                reko_other=row.get('Reko: Other'),
                sumber_info=row.get('Sumber Info'),
                info_sosmed=row.get('Info: Sosmed'),
                info_ecom=row.get('Info: Ecom'),
                info_wom=row.get('Info: WOM'),
                info_influencer=row.get('Info: Influencer'),
                info_offline=row.get('Info: Offline'),
                info_other=row.get('Info: Other'),
                toko_favorit=row.get('Toko Favorit'),
                beli_di=row.get('Beli di'),
                tier_kota=row.get('Tier Kota'),
            )
            count += 1
            
        print(f"✅ Selesai! Berhasil import {count} baris data ke database.")

if __name__ == '__main__':
    run()