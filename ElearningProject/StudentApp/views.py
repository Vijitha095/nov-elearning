from django.shortcuts import render
from django.views import View
from InstructorApp.models import Courses
# Create your views here.
class StudentHome(View):
    def get(self,request,*args,**kwargs):
        courses=Courses.objects.all()
        return render(request,'index.html',{'courses':courses})
    
class CourseRetrieve(View):
    def get(self,request,*args,**kwargs):
        course_id=kwargs.get("id")
        course=Courses.objects.get(id=course_id)
        return render(request,'course_retrieve.html',{'course':course})