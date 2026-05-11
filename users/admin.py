from django.contrib import admin

from .models import StudentProfile, StudentPassport, Teacher

admin.site.register(StudentProfile)
admin.site.register(StudentPassport)
admin.site.register(Teacher)