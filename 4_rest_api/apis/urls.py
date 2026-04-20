from django.urls import include, path
from rest_framework import routers  
from .views.v1.school import SchoolViewSet
from .views.v1.student import StudentViewSet
from .views.v1.teacher import TeacherViewSet

router = routers.DefaultRouter()  
router.register(r'schools', SchoolViewSet)
router.register(r'students', StudentViewSet)  
router.register(r'teachers', TeacherViewSet)

urlpatterns = [  
    path('', include(router.urls)),
]