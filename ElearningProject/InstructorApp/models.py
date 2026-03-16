from django.db import models
from django.contrib.auth.models import AbstractUser
# from django.contrib.auth.models import User
from django.db.models.signals import post_save
from embed_video.fields import EmbedVideoField
from django.db.models import Max

# Create your models here.
class User(AbstractUser):
    role=models.CharField(max_length=100,default="student")

    def __str__(self):
        return self.username
    
class Profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name="instructor")
    profile_pic=models.ImageField(upload_to="profile_pic",null=True,blank=True,default='profile_pic/default.jpg')
    expertise=models.CharField(max_length=100,null=True,blank=True)
    

def create_profile(sender,instance,created,**kwargs):
    if created and instance.role=="instructor":
        Profile.objects.create(user=instance)

post_save.connect(create_profile,User)


class Category(models.Model):
    category_name=models.CharField(max_length=100,unique=True)

    def __str__(self):
        return self.category_name
    
class Courses(models.Model):
    category=models.ManyToManyField(Category,related_name="category")
    instructor=models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True,related_name="owner")
    title=models.CharField(max_length=100,unique=True)
    decription=models.TextField()
    image=models.ImageField(upload_to="course_image",default="course_image/default.jpg")
    thumbnail=EmbedVideoField()
    price=models.DecimalField(decimal_places=2,max_digits=6)
    added_date=models.DateField(auto_now_add=True)
    updated_date=models.DateField(auto_now=True)

    def __str__(self):
        return self.title



class Modules(models.Model):
    course=models.ForeignKey(Courses,on_delete=models.CASCADE,related_name="modules")
    title=models.CharField(max_length=100,unique=True)
    order=models.IntegerField()

    def save(self,*args,**kwargs):
        modules=Modules.objects.filter(course=self.course) 
        max=modules.aggregate(maximum=Max("order")).get("maximum") or 0 
        self.order=max+1
        return super().save(*args,**kwargs)

    def __str__(self):
        return f"{self.course.title} - {self.title}"


class Lessons(models.Model):
    module=models.ForeignKey(Modules,on_delete=models.CASCADE,related_name="lessons")
    title=models.CharField(max_length=100,unique=True)
    video=EmbedVideoField()
    order=models.IntegerField()

    def save(self,*args,**kwargs):
        lessons=Lessons.objects.filter(module=self.module) 
        max=lessons.aggregate(maximum=Max("order")).get("maximum") or 0 
        self.order=max+1
        return super().save(*args,**kwargs)

    def __str__(self):
        return self.title
    

class Cart(models.Model):
    student=models.ForeignKey(User,on_delete=models.CASCADE,related_name="student_cart")
    course=models.ForeignKey(Courses,on_delete=models.CASCADE,related_name="cart")

    def __str__(self):
        return f"{self.student.username} - {self.course.title}"
    

class Order(models.Model):
    student=models.ForeignKey(User,on_delete=models.CASCADE,related_name="student_order")
    course=models.ManyToManyField(Courses,related_name="user_courses")
    total=models.DecimalField(decimal_places=2,max_digits=10)
    is_paid=models.BooleanField(default=False)
    rzp_order_id=models.CharField(max_length=100)
    date=models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username}"
    

class Wishlist(models.Model):
    student=models.ForeignKey(User,on_delete=models.CASCADE,related_name="student_wishlist")
    course=models.ForeignKey(Courses,on_delete=models.CASCADE,related_name="wishlist")

    def __str__(self):
        return f"{self.student.username} - {self.course.title}"


