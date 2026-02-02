from django.shortcuts import render,redirect
from django.views import View
from instructor.forms import *
from django.contrib import messages

# Create your views here.

class InstructorSignUPView(View):
    def get(self,request):
        form=InstructorForm
        return render(request,'instructorsignup.html',{'form':form})
    def post(self,request):
        form_data=InstructorForm(data=request.POST)
        if form_data.is_valid():
            form_data.save()
            messages.success(request,"instructor signup successfull")
            return redirect('instructor_signup')
        return render(request,'instructorsignup.html',{'form':form_data})