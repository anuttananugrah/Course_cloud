from django.urls import path
from instructor.views import*

urlpatterns=[
    path("instructor_signup",InstructorSignUPView.as_view(),name='instructor_signup')

]