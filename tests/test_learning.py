from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from learning.models import Course, Enrollment, Lesson, LessonProgress

User = get_user_model()

class LearningFlowTests(TestCase):
    def setUp(self):
        self.instructor = User.objects.create_user(username="teacher", password="StrongPass123!")
        self.student = User.objects.create_user(username="learner", password="StrongPass123!")
        self.course = Course.objects.create(
            title="Python Basics", short_description="Learn Python fundamentals",
            description="A beginner course.", instructor=self.instructor
        )
        self.lesson = Lesson.objects.create(course=self.course, title="Variables", content="Variables store values.", order=1)

    def test_home_lists_published_course(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Python Basics")

    def test_student_can_enroll(self):
        self.client.login(username="learner", password="StrongPass123!")
        response = self.client.post(reverse("enroll", args=[self.course.slug]))
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Enrollment.objects.filter(student=self.student, course=self.course).exists())

    def test_enrolled_student_can_mark_lesson_complete(self):
        Enrollment.objects.create(student=self.student, course=self.course)
        self.client.login(username="learner", password="StrongPass123!")
        response = self.client.post(reverse("mark_lesson_complete", args=[self.lesson.id]))
        self.assertEqual(response.status_code, 302)
        self.assertTrue(LessonProgress.objects.filter(student=self.student, lesson=self.lesson).exists())

    def test_unenrolled_student_cannot_open_private_lesson(self):
        self.client.login(username="learner", password="StrongPass123!")
        response = self.client.get(reverse("lesson_detail", args=[self.lesson.id]))
        self.assertEqual(response.status_code, 302)
