from django.contrib import admin
from .models import Course, Trainer, Student


class StudentAdmin(admin.ModelAdmin):
    list_display = ['student_id','student_name', 'email', 'is_active','trainer','enrolled_courses']
    list_filter = ['is_active','enrolled_courses']
    search_fields = ['first_name', 'last_name', 'email']
    list_editable = ['is_active','trainer','enrolled_courses']
    ordering = ['student_id']
    

class TrainerAdmin(admin.ModelAdmin):
    list_display = ['trainer_id','trainer_name', 'email', 'expertise', 'trainer_photo']
    list_filter = ['email','expertise']
    list_editable=['expertise','trainer_photo']
    search_fields = ['first_name', 'last_name', 'expertise']
    ordering =['trainer_id']
    

class CourseAdmin(admin.ModelAdmin):
    list_display = ['course_id','name', 'description', 'duration_in_week','broucher']
    list_filter = ['duration_in_week','name']
    search_fields = ['name', 'duration_in_week']
    list_editable = ['description','duration_in_week','broucher']
    ordering =['course_id']

# Register your models here.
admin.site.register(Course, CourseAdmin)
admin.site.register(Trainer, TrainerAdmin)
admin.site.register(Student, StudentAdmin)

