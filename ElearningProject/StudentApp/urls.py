from StudentApp import views
from django.urls import path

urlpatterns=[
    path('',views.StudentHome.as_view(),name="student_home"),
    path('course/retrieve/<int:id>',views.CourseRetrieve.as_view(),name="course_retrieve"),
    path('student/register',views.StudentRegister.as_view(),name="student_register"),
    path('student/login',views.StudentLogin.as_view(),name="student_login"),
    path('student/logout',views.Logout.as_view(),name="student_logout"),
    path('add/cart/<int:id>',views.AddToCart.as_view(),name="add_cart"),
    path('cart/list',views.CartSummary.as_view(),name="cart_summary"),
    path('cart/delete/<int:id>',views.CartDelete.as_view(),name="cart_delete"),
    path('payment',views.CheckoutView.as_view(),name="checkout_view"),
    path('confirm',views.PaymentConfirmation.as_view(),name="confirm"),
    path('mycourses',views.MyCourses.as_view(),name="mycourses"),
    path('lesson/<int:id>',views.LessonView.as_view(),name="lesson_view"),
    path('add/wishlist/<int:id>',views.AddToWishlist.as_view(),name="wishlist"),
    path('wishlist',views.WishlistView.as_view(),name="wishlist_view"),
    path('wishlist/delete/<int:id>',views.WishlistDelete.as_view(),name="wishlist_delete"),
]