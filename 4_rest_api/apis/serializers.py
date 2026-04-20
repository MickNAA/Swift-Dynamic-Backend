from rest_framework import serializers
from .models import School, Student, Teacher

class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        fields = ['id', 'name']

class StudentSerializer(serializers.ModelSerializer):
    school = serializers.StringRelatedField()

    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'student_code', 'grade', 'room', 'school']

class TeacherSerializer(serializers.ModelSerializer):  
    school = serializers.StringRelatedField()

    class Meta:
        model = Teacher
        fields = ['id', 'first_name', 'last_name', 'teacher_code', 'school']


# code here
