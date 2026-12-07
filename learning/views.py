from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Prefetch
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import CourseForm, LessonForm
from .models import Course, Enrollment, Lesson, LessonProgress, Quiz, QuizAttempt

def home(request):
    courses = Course.objects.filter(is_published=True).select_related("instructor").annotate(lesson_count=Count("lessons"))
    return render(request, "learning/home.html", {"courses": courses[:9]})

@login_required
def dashboard(request):
    enrollments = Enrollment.objects.filter(student=request.user).select_related("course", "course__instructor")
    created_courses = Course.objects.filter(instructor=request.user)
    progress = {}
    for enrollment in enrollments:
        total = enrollment.course.lessons.count()
        done = LessonProgress.objects.filter(student=request.user, lesson__course=enrollment.course).count()
        progress[enrollment.course_id] = {"total": total, "done": done, "percent": int(done * 100 / total) if total else 0}
    return render(request, "learning/dashboard.html", {
        "enrollments": enrollments, "created_courses": created_courses, "progress": progress
    })

def course_detail(request, slug):
    course = get_object_or_404(Course.objects.select_related("instructor").prefetch_related("lessons", "quizzes"), slug=slug, is_published=True)
    enrolled = request.user.is_authenticated and Enrollment.objects.filter(student=request.user, course=course).exists()
    completed_ids = set()
    if enrolled:
        completed_ids = set(LessonProgress.objects.filter(student=request.user, lesson__course=course).values_list("lesson_id", flat=True))
    return render(request, "learning/course_detail.html", {"course": course, "enrolled": enrolled, "completed_ids": completed_ids})

@login_required
def course_create(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save(commit=False)
            course.instructor = request.user
            course.save()
            messages.success(request, "Course created successfully. Add lessons from the course page.")
            return redirect(course)
    else:
        form = CourseForm()
    return render(request, "learning/form.html", {"form": form, "title": "Create a course"})

@login_required
def lesson_create(request, slug):
    course = get_object_or_404(Course, slug=slug, instructor=request.user)
    if request.method == "POST":
        form = LessonForm(request.POST)
        if form.is_valid():
            lesson = form.save(commit=False)
            lesson.course = course
            lesson.save()
            messages.success(request, "Lesson added.")
            return redirect(course)
    else:
        next_order = (course.lessons.order_by("-order").values_list("order", flat=True).first() or 0) + 1
        form = LessonForm(initial={"order": next_order})
    return render(request, "learning/form.html", {"form": form, "title": f"Add lesson to {course.title}"})

@login_required
def enroll(request, slug):
    course = get_object_or_404(Course, slug=slug, is_published=True)
    if request.method != "POST":
        return redirect(course)
    Enrollment.objects.get_or_create(student=request.user, course=course)
    messages.success(request, "You are enrolled in this course.")
    return redirect(course)

@login_required
def lesson_detail(request, lesson_id):
    lesson = get_object_or_404(Lesson.objects.select_related("course"), id=lesson_id)
    is_owner = lesson.course.instructor_id == request.user.id
    enrolled = Enrollment.objects.filter(student=request.user, course=lesson.course).exists()
    if not (lesson.is_preview or enrolled or is_owner):
        messages.info(request, "Enroll in this course to access the lesson.")
        return redirect(lesson.course)
    completed = LessonProgress.objects.filter(student=request.user, lesson=lesson).exists()
    return render(request, "learning/lesson_detail.html", {"lesson": lesson, "completed": completed})

@login_required
@require_POST
def mark_lesson_complete(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    enrolled = Enrollment.objects.filter(student=request.user, course=lesson.course).exists()
    if not enrolled and lesson.course.instructor_id != request.user.id:
        raise Http404
    LessonProgress.objects.get_or_create(student=request.user, lesson=lesson)
    messages.success(request, "Lesson marked as complete.")
    return redirect("lesson_detail", lesson_id=lesson.id)

@login_required
def take_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz.objects.select_related("course").prefetch_related("questions__choices"), id=quiz_id)
    if not Enrollment.objects.filter(student=request.user, course=quiz.course).exists() and quiz.course.instructor_id != request.user.id:
        messages.error(request, "Enroll in the course before taking its quiz.")
        return redirect(quiz.course)
    questions = list(quiz.questions.all())
    if request.method == "POST":
        correct = 0
        total = len(questions)
        for question in questions:
            selected = request.POST.get(f"question_{question.id}")
            if selected and question.choices.filter(id=selected, is_correct=True).exists():
                correct += 1
        score = int(correct * 100 / total) if total else 0
        passed = score >= quiz.pass_mark
        QuizAttempt.objects.create(student=request.user, quiz=quiz, score=score, passed=passed)
        messages.success(request, f"Quiz submitted. Your score: {score}% — {'Passed' if passed else 'Not passed yet'}.")
        return redirect(quiz.course)
    return render(request, "learning/quiz.html", {"quiz": quiz, "questions": questions})

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def signup(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account has been created.")
            return redirect("dashboard")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})
