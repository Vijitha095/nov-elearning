from StudentApp import views
from django.urls import path

urlpatterns=[
    path('',views.StudentHome.as_view(),name="student_home"),
    path('course/retrieve/<int:id>',views.CourseRetrieve.as_view(),name="course_retrieve"),
]