from django.shortcuts import render

# Create your views here.
def home(reqest):
    return render(reqest,"home.html")

def contact(reqest):
    return render(reqest,"contact.html")

def about(request):
    return render(request,"about.html")

def register(request):
    return render(request,"register.html")
