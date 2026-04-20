from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend  
from rest_framework.filters import SearchFilter

from apis.models import Teacher  
from apis.serializers import TeacherSerializer

class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['school']  
    search_fields = ['first_name', 'last_name', 'teacher_code']