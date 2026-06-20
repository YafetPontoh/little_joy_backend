from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Count, Avg

from .models import Review
from .serializers import ReviewSerializer
from products.models import Product, MonthlyPerformance


def _filtered(qs, params):
    source = params.get('source')
    product = params.get('product')
    approved = params.get('approved')

    if source:
        qs = qs.filter(source=source)

    if product:
        qs = qs.filter(product_id=product)

    if approved is not None:
        qs = qs.filter(
            is_approved=(approved.lower() == 'true')
        )

    return qs


class ReviewList(generics.ListCreateAPIView):
    """
    Admin:
    - List semua review
    - Create review manual
    """

    serializer_class = ReviewSerializer

    def get_queryset(self):
        return _filtered(
            Review.objects.all(),
            self.request.query_params
        )


class ReviewCreate(generics.CreateAPIView):
    """
    Public review submission.
    Selalu masuk sebagai pending.
    """

    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

    def perform_create(self, serializer):
        serializer.save(is_approved=False)


class ReviewDetail(generics.RetrieveUpdateDestroyAPIView):
    """
    Admin:
    - Detail review
    - Approve review
    - Delete review
    """

    queryset = Review.objects.all()
    serializer_class = ReviewSerializer


class AnalyticsDashboardView(APIView):
    def get(self, request):

        approved_reviews = Review.objects.filter(
            is_approved=True
        )

        total_products = Product.objects.count()

        total_reviews = approved_reviews.count()

        avg_rating = (
            approved_reviews
            .aggregate(avg=Avg('rating'))
            .get('avg')
            or 0
        )

        source_counts = (
            approved_reviews
            .values('source')
            .annotate(count=Count('id'))
        )

        source_data = [
            {
                'name': item['source'],
                'value': item['count']
            }
            for item in source_counts
        ]

        performance_records = (
            MonthlyPerformance.objects
            .all()
            .order_by('month')
        )

        monthly_trend = [
            {
                'name': record.month.strftime('%b'),
                'clicks': record.outbound_clicks,
                'views': record.page_views
            }
            for record in performance_records
        ]

        return Response({
            'total_products': total_products,
            'total_reviews': total_reviews,
            'avg_rating': round(avg_rating, 1),
            'source_data': source_data,
            'monthly_trend': monthly_trend
        })