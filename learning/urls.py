from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("accounts/signup/", views.signup, name="signup"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("courses/<slug:slug>/", views.course_detail, name="course_detail"),
    path("courses/create/", views.course_create, name="course_create"),
    path("courses/<slug:slug>/lessons/add/", views.lesson_create, name="lesson_create"),
    path("lessons/<int:lesson_id>/", views.lesson_detail, name="lesson_detail"),
    path("lessons/<int:lesson_id>/complete/", views.mark_lesson_complete, name="mark_lesson_complete"),
    path("courses/<slug:slug>/enroll/", views.enroll, name="enroll"),
    path("quizzes/<int:quiz_id>/", views.take_quiz, name="take_quiz"),
]
