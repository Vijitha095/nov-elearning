from InstructorApp.models import Order

def mycourses_count(request):
    if request.user.is_authenticated:
        count=0
        orders=Order.objects.filter(student=request.user,is_paid=True)
        for order in orders:
            count+=order.course.all().count()
            return {'order_count':count}
    else:
        return {'order_count':0}
    

# [ord-1
# ord-2]