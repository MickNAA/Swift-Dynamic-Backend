from django_filters import FilterSet
from .models import Student, Teacher

class StudentFilter(FilterSet):
    class Meta:
        model = Student
        fields = ['grade', 'room', 'school']

class TeacherFilter(FilterSet):  
    class Meta:
        model = Teacher
        fields = ['school']

# code here
