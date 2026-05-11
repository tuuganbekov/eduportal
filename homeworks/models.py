from django.db import models

from courses.models import Lesson
from users.models import StudentProfile


class Homework(models.Model):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="homeworks")
    title = models.CharField(max_length=120)
    max_score = models.PositiveIntegerField(default=100)
    deadline = models.DateTimeField()

    def __str__(self):
        return self.title
    

class Submission(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("checked", "Checked"),
        ("rejected", "Rejected"),
    ]
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name="submissions")
    homework = models.ForeignKey(Homework, on_delete=models.CASCADE, related_name="submissions")
    answer_text = models.TextField()
    score = models.PositiveIntegerField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.full_name} - {self.homework.title}"
