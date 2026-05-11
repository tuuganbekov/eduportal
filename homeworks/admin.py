from django.contrib import admin

# Register your models here.
from .models import Homework, Submission

admin.site.register(Homework)
admin.site.register(Submission)