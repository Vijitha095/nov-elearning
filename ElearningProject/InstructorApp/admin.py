from django.contrib import admin
from InstructorApp.models import Category,Courses,Modules,Lessons,Order
# Register your models here.
admin.site.register(Category)

class CourseAdmin(admin.ModelAdmin):
    exclude=['instructor']

    def save_model(self, request, obj, form, change):
        if not change:
            obj.instructor=request.user
        return super().save_model(request, obj, form, change)
        
admin.site.register(Courses,CourseAdmin)

class ModuleAdmin(admin.ModelAdmin):
    exclude=['order']
admin.site.register(Modules,ModuleAdmin)

class LessonAdmin(admin.ModelAdmin):
    exclude=['order']
admin.site.register(Lessons,LessonAdmin)


admin.site.register(Order)