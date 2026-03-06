from django.urls import path
from InstructorApp import views

urlpatterns=[
    path('register',views.InstructorRegisterView.as_view(),name="instructor_view")
]

