from rest_framework import viewsets  
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

from apis.models import Student
from apis.serializers import StudentSerializer

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]  
    filterset_fields = ['grade', 'room', 'school']
    search_fields = ['first_name', 'last_name', 'student_code']