from django.shortcuts import render,redirect
from django.views import View
from InstructorApp.models import Courses,Cart,Order,Lessons,Modules,Wishlist
from InstructorApp.forms import UserRegisterForm
from django.contrib.auth import authenticate,login,logout
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
import razorpay
from django.contrib import messages


RZP_API_KEY="rzp_test_SPruHqbXcA3gDg"
RZP_KEY_SECRET="D8zoMcY3GNHhHo121ctbUR3X"

def login_required(fn):
    def wrapper(request,*args,**kwargs):
        if not request.user.is_authenticated:
            return redirect('student_login')
        else:
            return fn(request,*args,**kwargs)
    return wrapper

class StudentHome(View):
    def get(self,request,*args,**kwargs):
        courses=Courses.objects.all()   # [order1-c1,c2,ord2-c3]
        purchased_courses=Order.objects.filter(student=request.user,is_paid=True).values_list("course",flat=True)
        print(purchased_courses)
        return render(request,'index.html',{'courses':courses,"purchased_courses":purchased_courses})  # [1,2,]
    
class CourseRetrieve(View):
    def get(self,request,*args,**kwargs):
        course_id=kwargs.get("id")
        course=Courses.objects.get(id=course_id)
        return render(request,'course_retrieve.html',{'course':course})

class StudentRegister(View):
    def get(self,request,*args,**kwargs):
        form=UserRegisterForm()
        return render(request,'user_register.html',{'form':form})
    
    def post(self,request,*args,**kwargs):
        form=UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("student_login")
        
class StudentLogin(View):
    def get(self,request,*args,**kwargs):
        form=UserRegisterForm()
        return render(request,'user_register.html',{'form':form})
    
    def post(self,request,*args,**kwargs):
        username=request.POST.get("username")
        psw=request.POST.get("password")
        res=authenticate(request,username=username,password=psw)
        if res:
            login(request,res)
            if res.role=="student":
                return redirect("student_home")
            
class Logout(View):
    def get(self,request):
        logout(request)
        return redirect("student_login")

@method_decorator(login_required,name="dispatch")
class AddToCart(View):
    def get(self,request,*args,**kwargs):
        course=Courses.objects.get(id=kwargs.get("id"))
        student=request.user
        obj,created=Cart.objects.get_or_create(course=course,student=student)
        print(obj)
        print(created)
        return redirect("student_home")

@method_decorator(login_required,name="dispatch")
class CartSummary(View):
    def get(self,request,*args,**kwargs):
        cart_list=Cart.objects.filter(student=request.user)   # [cart1,cart2]
        total=sum([cart.course.price for cart in cart_list])  #sum() [100,200]
        return render(request,'cart_summary.html',{'cart_list':cart_list,"total":total})

class CartDelete(View):
    def get(self,request,*args,**kwargs):
        Cart.objects.get(id=kwargs.get("id")).delete()
        return redirect("cart_summary")



class CheckoutView(View):
    def get(self,request,*args,**kwargs):
        cart_list=Cart.objects.filter(student=request.user)
        total=sum([cart.course.price for cart in cart_list])
        order=Order.objects.create(student=request.user,total=total)
        if cart_list:
            for cart in cart_list:
                order.course.add(cart.course)
                order.save()
                cart.delete()

        client = razorpay.Client(auth=(RZP_API_KEY,RZP_KEY_SECRET))
        DATA = {
            "amount": int(total*100),
            "currency": "INR",
            "receipt": "receipt#1",
            "notes": {
                "key1": "value3",
                "key2": "value2"
            }
        }
        payment=client.order.create(data=DATA)
        print(payment)
        order_id=payment.get("id")
        order.rzp_order_id=order_id
        order.save()
        context={
            "RZP_API_KEY":RZP_API_KEY,
            "amount":total,
            "order_id":order_id
        }
        return render(request,'payment.html',context)


@method_decorator(csrf_exempt,name="dispatch")
class PaymentConfirmation(View):
    def post(self,request,*args,**kwargs):
        client = razorpay.Client(auth=(RZP_API_KEY, RZP_KEY_SECRET))
        res=client.utility.verify_payment_signature(request.POST)
        print(res)
        order_id=request.POST.get("razorpay_order_id")
        order=Order.objects.get(rzp_order_id=order_id)
        order.is_paid=True
        order.save()
        return redirect("student_home")
    

class MyCourses(View):
    def get(self,request,*args,**kwargs):
        orders=Order.objects.filter(student=request.user,is_paid=True)
        return render(request,'mycourses.html',{'orders':orders})

class LessonView(View):
    def get(self,request,*args,**kwargs):
        course=Courses.objects.get(id=kwargs.get("id"))
        # if "module" in request.GET:
        #     module_id=request.GET.get("module")
        # else:
        #     module_id=course.modules.all().first().id
        module_id=request.GET.get("module") if "module" in request.GET else course.modules.all().first().id
        module=Modules.objects.get(id=module_id)
        lesson_id=request.GET.get("lesson") if "lesson" in request.GET else module.lessons.all().first().id
        lesson=Lessons.objects.get(id=lesson_id)
        return render(request,'lesson.html',{'course':course,'lesson':lesson})
    
@method_decorator(login_required,name="dispatch")
class AddToWishlist(View):
    def get(self,request,*args,**kwargs):
        course=Courses.objects.get(id=kwargs.get("id"))
        obj,created=Wishlist.objects.get_or_create(student=request.user,course=course)
        if created:
            messages.success(request,"Course Added to Wishlist")
        else:
            messages.warning(request,"Course already in Wishlist")
        return redirect("student_home")
        

class WishlistView(View):
    def get(self,request,*args,**kwargs):
        wish_list=Wishlist.objects.filter(student=request.user)
        return render(request,'wishlist.html',{'wish_list':wish_list})
    

class WishlistDelete(View):
    def get(self,request,*args,**kwargs):
        Wishlist.objects.get(id=kwargs.get("id")).delete()
        return redirect("wishlist_view")
    

# py-django
# students=[] ,{key:value} python object

# js-angular,react
#     # (1,2,3)
# table-[] array
# object {}
# form-{stud1}  json

# serialization   json-python object
# de-serialization  python object to json
