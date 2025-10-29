from django.db import models

class Class(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.class_name


class Course(models.Model):
    course_name = models.CharField(max_length=100)

    def __str__(self):
        return self.course_name


class Student(models.Model):
    roll_number = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=[("Male", "Male"), ("Female", "Female")])
    dob = models.DateField()
    contact_no = models.CharField(max_length=15)

    # Predefined course choices
    COURSE_CHOICES = [
        ("Python", "Python"),
        ("PHP", "PHP"),
        ("C", "C"),
        ("C++", "C++"),
        ("Java", "Java"),
        ("AI", "AI"),
    ]
    course = models.CharField(max_length=20, choices=COURSE_CHOICES)

    admission_date = models.DateField()
    state = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
    pin_code = models.CharField(max_length=10)
    address = models.TextField()

    def __str__(self):
        return f"{self.roll_number} - {self.name}"



class Result(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    marks = models.IntegerField()
    grade = models.CharField(max_length=5)

    def __str__(self):
        return f"{self.student.name} - {self.subject} ({self.grade})"
