from django.shortcuts import render,redirect
from django.views import View
from InstructorApp.models import User
from InstructorApp.forms import UserRegisterForm
from django.http import HttpResponse
# Create your views here.
class InstructorRegisterView(View):
    def get(self,request,*args,**kwargs):
        form_instance=UserRegisterForm()
        return render(request,'user_register.html',{'form':form_instance})

    def post(self,request,*args,**kwargs):
        form=UserRegisterForm(request.POST)
        if form.is_valid():
            form.instance.role="instructor"
            form.instance.is_superuser=True
            form.instance.is_staff=True
            form.save()
            return HttpResponse("Instructor Added")
        else:
            return redirect("instructor_view")

