from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Class
from django.shortcuts import render, get_object_or_404
from .models import Course, Student, Result
from .forms import StudentForm


def register_user(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return redirect("register")
        user = User.objects.create_user(username=username, password=password)
        user.save()
        messages.success(request, "Account created successfully! Please login.")
        return redirect("login")
    return render(request, "studentapp/register.html")

def login_user(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password")
    return render(request, "studentapp/login.html")


@login_required(login_url="login")
def base(request):
    return render(request, 'studentapp/base.html')


# Home Page
def home(request):
    return render(request, 'studentapp/home.html')

# Course Page
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'studentapp/course_list.html', {'courses': courses})

# Student Page
def student_list(request):
    students = Student.objects.all()
    return render(request, 'studentapp/student_list.html', {'students': students})

# Result Page
def result_list(request):
    results = Result.objects.all()
    return render(request, 'studentapp/result_list.html', {'results': results})

# View Student Result (search by roll number)
def view_student_result(request):
    query = request.GET.get('roll_number')  # take roll number from form input
    student = None
    results = None
    if query:
        student = get_object_or_404(Student, roll_number=query)
        results = Result.objects.filter(student=student)
    return render(request, 'studentapp/view_student_result.html', {
        'student': student,
        'results': results,
    })

def student(request):
    search_query = request.GET.get("roll_number", "")
    if search_query:
        students = Student.objects.filter(roll_number__icontains=search_query)
    else:
        students = Student.objects.all()

    if request.method == "POST":
        if "save" in request.POST:
            form = StudentForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect("student")
        elif "update" in request.POST:
            roll = request.POST.get("roll_number")
            student_obj = get_object_or_404(Student, roll_number=roll)
            form = StudentForm(request.POST, instance=student_obj)
            if form.is_valid():
                form.save()
                return redirect("student")
        elif "delete" in request.POST:
            roll = request.POST.get("roll_number")
            student_obj = get_object_or_404(Student, roll_number=roll)
            student_obj.delete()
            return redirect("student")
        elif "clear" in request.POST:
            return redirect("student")
    else:
        form = StudentForm()

    return render(request, "studentapp/student.html", {
        "form": form,
        "students": students,
        "search_query": search_query
    })
