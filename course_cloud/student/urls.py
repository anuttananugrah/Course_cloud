from django.urls import path
from student.views import *


urlpatterns=[
    path("studentregistration",StudentCreationView.as_view(),name="stdreg"),
        path("studenthome",HomeView.as_view(),name="stdhome"),
        path("Course-details/<int:pk>",CourseDetailsView.as_view(),name="listcourse"),


]