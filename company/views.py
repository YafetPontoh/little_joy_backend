import csv
import io
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics
from rest_framework.parsers import MultiPartParser
from .models import CompanyActivity, SurveySummary, SurveyResponse, SurveyHighlight, ContactMessage
from .serializers import CompanyActivitySerializer, ContactMessageSerializer
from rest_framework import viewsets
from rest_framework import serializers
from .models import ParentsLove
from .models import HeroSlide
from django.contrib.admin.models import LogEntry
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from django.core.mail import send_mail


# API untuk Activities & Community Hub
class ActivityList(generics.ListCreateAPIView):
    serializer_class = CompanyActivitySerializer

    def get_queryset(self):
        qs = CompanyActivity.objects.all().order_by('-created_at')
        act_type = self.request.query_params.get('type')
        if act_type:
            qs = qs.filter(activity_type=act_type)
        return qs
    
class ActivityDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = CompanyActivity.objects.all()
    serializer_class = CompanyActivitySerializer

class SurveyDashboardAPI(APIView):
    def get(self, request):
        total_responden = SurveyResponse.objects.count()
        
        masih_aktif = SurveyResponse.objects.filter(masih_pakai__icontains='Ya').count()
        rekomendasi = SurveyResponse.objects.filter(rekomendasikan__icontains='Ya').count()

        pct_aktif = round((masih_aktif / total_responden * 100), 1) if total_responden > 0 else 0
        pct_rekomendasi = round((rekomendasi / total_responden * 100), 1) if total_responden > 0 else 0

        summaries = SurveySummary.objects.all().values('urutan', 'judul', 'konten')

        # --- BARU: Ambil 5 responden terbaru (Hanya data aman) ---
        recent_respondents = SurveyResponse.objects.exclude(nama_moms__isnull=True).exclude(nama_moms__exact='').order_by('-id')[:5].values(
            'nama_moms', 'usia_anak', 'produk_pernah_dibeli'
        )

        return Response({
            "total_responden": total_responden,
            "pct_aktif": pct_aktif,
            "pct_rekomendasi": pct_rekomendasi,
            "summaries": list(summaries),
            "recent_respondents": list(recent_respondents) # <-- Dikirim ke React
        })

class SurveyImportAPI(APIView):
    parser_classes = [MultiPartParser] # Penting: Agar API bisa menerima file upload

    def post(self, request, format=None):
        file_obj = request.FILES.get('file')
        if not file_obj:
            return Response({'error': 'Tidak ada file yang diunggah'}, status=400)

        try:
            decoded_file = file_obj.read().decode('utf-8-sig')
            io_string = io.StringIO(decoded_file)
            reader = csv.DictReader(io_string)
            count = 0
            
            # Jika ingin MENGHAPUS data lama setiap kali import baru, buka komentar di bawah ini:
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
                
            return Response({'message': f'Berhasil mengimpor {count} data responden!'})
        
        except Exception as e:
            return Response({'error': str(e)}, status=500)
        
        
class SurveySummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = SurveySummary
        fields = '__all__'

# ViewSet otomatis untuk Create, Read, Update, Delete (CRUD)
class SurveySummaryViewSet(viewsets.ModelViewSet):
    queryset = SurveySummary.objects.all().order_by('urutan')
    serializer_class = SurveySummarySerializer
    

class HeroSlideSerializer(serializers.ModelSerializer):
    class Meta:
        model = HeroSlide
        fields = '__all__'

class HeroSlideViewSet(viewsets.ModelViewSet):
    # Hanya tampilkan slide yang status is_active-nya True
    queryset = HeroSlide.objects.filter(is_active=True).order_by('order')
    serializer_class = HeroSlideSerializer
    
class RecentLogsAPI(APIView):
    def get(self, request):
        logs = LogEntry.objects.select_related('user', 'content_type').order_by('-action_time')[:5]
        data = []
        for log in logs:
            action = "Added" if log.action_flag == 1 else "Changed" if log.action_flag == 2 else "Deleted"
            
            # SAFEGUARD: Cek apakah user-nya ada, kalau tidak tulis 'System'
            username = log.user.username if log.user else "System"
            
            data.append({
                "id": log.id,
                "user": username,
                "action": action,
                "object": log.object_repr,
                "time": log.action_time.strftime("%d %b %Y, %H:%M")
            })
        return Response(data)
    
class ParentsLoveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParentsLove
        fields = '__all__'

class ParentsLoveViewSet(viewsets.ModelViewSet):
    queryset = ParentsLove.objects.all().order_by('-created_at')
    serializer_class = ParentsLoveSerializer
    
class SurveyHighlightSerializer(serializers.ModelSerializer):
    class Meta:
        model = SurveyHighlight
        fields = '__all__'

class SurveyHighlightViewSet(viewsets.ModelViewSet):
    # Hanya menarik data yang aktif, diurutkan berdasarkan kolom 'order'
    queryset = SurveyHighlight.objects.filter(is_active=True).order_by('order')
    serializer_class = SurveyHighlightSerializer

# Gunakan CreateAPIView agar endpoint ini murni untuk menerima data (POST)
class ContactMessageCreateAPIView(generics.CreateAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    permission_classes = [AllowAny]
    
    def perform_create(self, serializer):
        instance = serializer.save()
        try:
            send_mail(
                f"Pesan Baru dari {instance.name}",
                instance.message,
                'noreply@littlejoy.id',
                ['dataanalyst@littlejoy.id'], # Email admin kamu
                fail_silently=True,
            )
        except Exception:
            pass
        
class ContactMessageListAPIView(generics.ListAPIView):
    queryset = ContactMessage.objects.all().order_by('-created_at')
    serializer_class = ContactMessageSerializer
    permission_classes = [IsAuthenticated]