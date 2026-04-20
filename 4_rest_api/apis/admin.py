from django.contrib import admin
from .models import School, Student, Teacher

@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']

@admin.register(Student)  
class StudentAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'student_code', 'grade', 'room', 'school']
    list_filter = ['grade', 'room', 'school']
    search_fields = ['first_name', 'last_name', 'student_code'] 

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'teacher_code', 'school']  
    list_filter = ['school']
    search_fields = ['first_name', 'last_name', 'teacher_code']

# Register your models here.
