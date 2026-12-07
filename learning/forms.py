from django import forms
from .models import Course, Lesson

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title", "short_description", "description", "category", "level", "is_published"]
        widgets = {
            "short_description": forms.TextInput(attrs={"placeholder": "A short summary of this course"}),
            "description": forms.Textarea(attrs={"rows": 5}),
        }

class LessonForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = ["title", "content", "video_url", "order", "is_preview"]
        widgets = {"content": forms.Textarea(attrs={"rows": 7})}
