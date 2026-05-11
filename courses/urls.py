from django.urls import path

from courses.views import (
    course_list_create_view
)


urlpatterns = [
    path("list/", course_list_create_view),
]
