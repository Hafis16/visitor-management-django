from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from .models import Visitor
from .serializers import VisitorSerializer

class VisitorViewSet(viewsets.ModelViewSet):
    queryset = Visitor.objects.all()
    serializer_class = VisitorSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'phone']

    def get_queryset(self):
        queryset = super().get_queryset()
        date_param = self.request.query_params.get('date')
        if date_param:
            queryset = queryset.filter(check_in_time__date=date_param)
        return queryset

    @action(detail=False, methods=['get'])
    def active(self, request):
        active_visitors = self.queryset.filter(check_out_time__isnull=True)
        serializer = self.get_serializer(active_visitors, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'], url_path='checkout')
    def checkout(self, request, pk=None):
        visitor = self.get_object()
        if visitor.check_out_time:
            return Response({'detail': 'Visitor already checked out.'}, status=status.HTTP_400_BAD_REQUEST)
        
        visitor.check_out_time = timezone.now()
        visitor.save()
        serializer = self.get_serializer(visitor)
        return Response(serializer.data)
