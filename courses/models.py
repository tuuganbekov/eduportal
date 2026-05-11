from django.db import models

from users.models import Teacher, StudentProfile


class Course(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    lessons_count = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name="courses")
    students = models.ManyToManyField(StudentProfile, related_name="courses", blank=True)

    def __str__(self):
        return self.title
    

class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=120)
    order = models.PositiveIntegerField()
    duration_minutes = models.PositiveIntegerField()
    is_open = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.course.title} - {self.title}"
