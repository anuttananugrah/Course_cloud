from django.shortcuts import render,redirect
from django.views import View
from django.views.generic import CreateView,TemplateView,FormView,ListView
from django.urls import reverse_lazy,reverse
from django.contrib.auth import authenticate,login,logout
from student.forms import *
from django.contrib import messages
from instructor.models import Course

# Create your views here.

# class StudentCreationView(View):
#     template_name="student_registration.html"
#     form_class=StudentRegistrationForm
#     succes_url="signin"
#     def get(self,request):
#         form=StudentRegistrationForm()
#         return render(request,self.template_name,{"form":form})
#     def post(self,request):
#         form_data=StudentRegistrationForm(data=request.POST)
#         if form_data.is_valid():
#             form_data.save()
#             return redirect(self.succes_url)
#         return render(request,self.template_name,{"form":form_data})


class StudentCreationView(CreateView):
    template_name="student_registration.html"
    form_class=StudentRegistrationForm
    success_url=reverse_lazy("stdlog")

    def form_valid(self, form):
        messages.success(self.request,"Registration Successfull")
        return super().form_valid(form)

class StudentSigninView(FormView):
    template_name="student_signin.html"
    form_class=StudentSignInForm
    def post(self, request):
        form_data=StudentSignInForm(data=request.POST)
        if form_data.is_valid():
            username=form_data.cleaned_data.get("username")
            password=form_data.cleaned_data.get("password")
            user=authenticate(request,username=username,password=password)
            print(username,password)
            if user:
                login(request,user)
                if user.role=="Student":
                    return redirect("stdhome")
                elif user.role=="Instructor":
                    return redirect(reverse("admin:index"))
            else:
                messages.warning(request,"Invalid Credentials")
                return redirect("stdlog")
        
            messages.error(request,"Invalid ")
        return render(request,"student_signin.html",{"form":form_data})

class HomeView(ListView):
    template_name="studenthome.html"
    queryset=Course.objects.all()
    context_object_name="data"
    
class CourseDetailsView(View):
    def get(self,request,*args,**kwargs):
        cid=kwargs.get('pk')
        course=Course.objects.get(id=cid)
        return render(request,"coursedetails.html",{"object":course})