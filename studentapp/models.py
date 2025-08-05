from django.db import models

#class
class Class(models.Model):
    name = models.CharField(max_length=100)
    class_no = models.IntegerField(max_length=100)

    def __str__(self):
        return f"{self.name} ({self.class_no})"
    
#course

class Course(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

#student details

class student(models.Model):
    name = models.CharField(max_length=100)
    roll_no = models.CharField(max_length=100, unique=True)
    student_class = models.ForeignKey(Class, on_delete=models.CASCADE)
    Course = models.ManyToManyField(Course)
    
    def __str__(self):
        return f"{self.name} ({self.roll_no})"
    
#Result

class StudentResult(models.Model):
    student = models.ForeignKey(student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    marks = models.DecimalField(max_digits=5, decimal_places=2)

    def __str__(self):
        return f"{self.student.name} - {self.course.name}: {self.marks}"