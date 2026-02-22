from django.http import HttpResponse
from django.shortcuts import render
from academy.models import Course, Trainer, Student

# Create your views here.
def home(request):
    context = {
        "total_courses": Course.objects.count(),
        "total_trainers": Trainer.objects.count(),
        "total_students": Student.objects.count(),
    }

    return render(request, "academy/home.html", context)

def course_list(request):
    # courses = Course.objects.all()
    context = {
        "courses": Course.objects.all()
    }
    return render(request, "academy/courselist.html", context)

def student_list(request):
    context = {
        "students": Student.objects.all()
    }
    return render(request, "academy/studentlist.html", context)

def trainer_list(request):
   context = {
        "trainers": Trainer.objects.all()
    }
   return render(request, "academy/trainerlist.html", context)