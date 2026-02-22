from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

# Create your models here.
class Course(models.Model):
    course_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)
    description = models.CharField(max_length=100) 
    duration_in_week = models.PositiveIntegerField(help_text="Duration in weeks",validators=[MinValueValidator(1), MaxValueValidator(52)])
    broucher = models.FileField(upload_to='course_images/',null=True,blank=True)

    def __str__(self):
        return f"{self.name}"
    
    # def duration_weeks(self):
    #     return f"{self.duration}"
    

class Trainer(models.Model):
    trainer_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    expertise_option = ['Python', 'Django', 'Data Science', 'Machine Learning', 'Web Development']
    expertise = models.CharField(max_length=50, choices=[(option, option) for option in expertise_option])
    trainer_photo = models.ImageField(upload_to='trainer_photos/',null=True,blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    def trainer_name(self):
        return f"{self.first_name} {self.last_name}"

class Student(models.Model):
    student_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    enrolled_courses = models.ForeignKey(Course,on_delete=models.SET_NULL,null=True,blank=True)
    is_active = models.BooleanField(default=True)
    trainer =models.ForeignKey(Trainer,on_delete=models.SET_NULL,null=True,blank=True)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    def student_name(self):
        return f"{self.first_name} {self.last_name}"
    
  