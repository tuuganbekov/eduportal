from django.db import models


class StudentProfile(models.Model):
    LEVEL_CHOICES = [
        ("beginner", "Beginner"),
        ("junior", "Junior"),
        ("middle", "Middle"),
    ]
    full_name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    age = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)
    bio = models.TextField(null=True, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default="beginner")

    def __str__(self):
        return self.full_name
    

class StudentPassport(models.Model):
    student = models.OneToOneField(
        StudentProfile,
        on_delete=models.CASCADE,
        related_name="passport"
    )
    passport_number = models.CharField(max_length=20, unique=True)
    country = models.CharField(max_length=50)
    issued_at = models.DateField()

    def __str__(self):
        return f"{self.student.full_name} - {self.passport_number}"
    

class Teacher(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    experience_years = models.PositiveIntegerField(default=0)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.full_name