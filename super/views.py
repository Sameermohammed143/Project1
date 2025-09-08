from django.shortcuts import render

def landing(request):
    return render(request,"index.html")

def loding(request):
    return render(request,"student_list.html")