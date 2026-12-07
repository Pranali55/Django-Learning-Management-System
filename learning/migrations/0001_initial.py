# Generated initial schema for the Learning Management System.
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models
import django.core.validators

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name="Course", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("title", models.CharField(max_length=180)),
            ("slug", models.SlugField(blank=True, max_length=200, unique=True)),
            ("short_description", models.CharField(max_length=280)),
            ("description", models.TextField()),
            ("category", models.CharField(default="General", max_length=80)),
            ("level", models.CharField(choices=[("beginner","Beginner"),("intermediate","Intermediate"),("advanced","Advanced")], default="beginner", max_length=20)),
            ("is_published", models.BooleanField(default=True)),
            ("created_at", models.DateTimeField(auto_now_add=True)),
            ("updated_at", models.DateTimeField(auto_now=True)),
            ("instructor", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="created_courses", to=settings.AUTH_USER_MODEL)),
        ], options={"ordering":["-created_at"]}),
        migrations.CreateModel(name="Enrollment", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("enrolled_at", models.DateTimeField(auto_now_add=True)),
            ("course", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="enrollments", to="learning.course")),
            ("student", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="enrollments", to=settings.AUTH_USER_MODEL)),
        ], options={"ordering":["-enrolled_at"]}),
        migrations.CreateModel(name="Lesson", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("title", models.CharField(max_length=180)),
            ("content", models.TextField()),
            ("video_url", models.URLField(blank=True)),
            ("order", models.PositiveIntegerField(default=1)),
            ("is_preview", models.BooleanField(default=False)),
            ("course", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="lessons", to="learning.course")),
        ], options={"ordering":["order","id"]}),
        migrations.CreateModel(name="LessonProgress", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("completed_at", models.DateTimeField(auto_now_add=True)),
            ("lesson", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="progress_records", to="learning.lesson")),
            ("student", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="lesson_progress", to=settings.AUTH_USER_MODEL)),
        ]),
        migrations.CreateModel(name="Quiz", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("title", models.CharField(max_length=180)),
            ("pass_mark", models.PositiveSmallIntegerField(default=60, validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(100)])),
            ("course", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="quizzes", to="learning.course")),
        ]),
        migrations.CreateModel(name="Question", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("text", models.TextField()),
            ("order", models.PositiveIntegerField(default=1)),
            ("quiz", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="questions", to="learning.quiz")),
        ], options={"ordering":["order","id"]}),
        migrations.CreateModel(name="Choice", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("text", models.CharField(max_length=500)),
            ("is_correct", models.BooleanField(default=False)),
            ("question", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="choices", to="learning.question")),
        ]),
        migrations.CreateModel(name="QuizAttempt", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("score", models.PositiveSmallIntegerField(default=0)),
            ("passed", models.BooleanField(default=False)),
            ("attempted_at", models.DateTimeField(auto_now_add=True)),
            ("quiz", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="attempts", to="learning.quiz")),
            ("student", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="quiz_attempts", to=settings.AUTH_USER_MODEL)),
        ]),
        migrations.AddConstraint(model_name="enrollment", constraint=models.UniqueConstraint(fields=("student","course"), name="unique_student_course")),
        migrations.AddConstraint(model_name="lesson", constraint=models.UniqueConstraint(fields=("course","order"), name="unique_lesson_order_per_course")),
        migrations.AddConstraint(model_name="lessonprogress", constraint=models.UniqueConstraint(fields=("student","lesson"), name="unique_student_lesson_progress")),
    ]
