from django import forms
from django.contrib.auth.forms import UserCreationForm
from instructor.models import User


class StudentRegistrationForm(UserCreationForm):
    class Meta:
        model=User
        fields=["first_name","username","email"]

class StudentSignInForm(forms.Form):
    username=forms.CharField(max_length=100,widget=forms.TextInput(attrs={'placeholder':'Enter Username','class':'m-2 text-black rounded-xl p-2 bg-blue-100'})) 
    password=forms.CharField(max_length=100,widget=forms.PasswordInput(attrs={'placeholder':'Enter Password','class':'m-2 text-black rounded-xl p-2 bg-blue-100'})) 
 