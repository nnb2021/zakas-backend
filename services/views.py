from rest_framework import generics
from .models import Service
from .serializers import ServiceSerializer


class ServiceListView(generics.ListAPIView):
    serializer_class = ServiceSerializer

    def get_queryset(self):
        queryset = Service.objects.all().order_by("-created_at")

        category = self.request.GET.get("category")

        if category:
            queryset = queryset.filter(category_id=category)

        return queryset