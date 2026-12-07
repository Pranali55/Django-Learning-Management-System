from django.contrib import admin
from .models import Course, Enrollment, Lesson, LessonProgress, Quiz, Question, Choice, QuizAttempt

class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 0

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 0

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "instructor", "category", "level", "is_published", "created_at")
    list_filter = ("level", "category", "is_published")
    search_fields = ("title", "instructor__username")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [LessonInline]

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 2

@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "pass_mark")
    inlines = [QuestionInline]

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]

admin.site.register([Enrollment, LessonProgress, QuizAttempt, Lesson, Choice])
