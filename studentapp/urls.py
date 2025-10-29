from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path("", views.register_user, name="register"),   # Default = register page
    path("login/", views.login_user, name="login"),

    # Main App
    path("home/", views.base, name="home"),
    path("student/", views.student, name="student"),
    path("course/", views.course_list, name="course_list"), 
    path("result/", views.result_list, name="result_list"),
    path("view_result/", views.view_student_result, name="view_student_result"),

]


