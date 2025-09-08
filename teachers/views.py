from django.shortcuts import render,redirect
from .models import Teacher, Student
from django.db import IntegrityError
# Create your views here.

def teacher_list(request):
    teachers=Teacher.objects.all()
    return render(request,"index.html", {"allteachers":teachers})

def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'allstudents': students})

def add_teacher(request):
    if request.method == "POST":
        name = request.POST.get('name')
        subject = request.POST.get('subject')
        contact = request.POST.get('contact')
        email = request.POST.get('email')
        image = request.FILES.get('image')
         # Check if email already exists
        if Teacher.objects.filter(email=email).exists():
            return render(request, "add_teacher.html", {
                "error": "A teacher with this email already exists."
            })
        try:
            teacher = Teacher(
                name=name,
                subject=subject,
                contact=contact,
                email=email,
                image=image if image else None
            )
            teacher.save()
            return redirect("all-teachers")
        except IntegrityError:
            return render(request, "add_teacher.html",{
                "error":"Database error occurred. please try again." 
            })
    return render(request, "add_teacher.html")

def update_teacher(request, id):
    if request.method == "POST":
        name = request.POST.get('name')
        subject = request.POST.get('subject')
        contact = request.POST.get('contact')
        email = request.POST.get('email')
        image = request.FILES.get('image')

        teacher = Teacher(
            id = id,
            name=name,
            subject=subject,
            contact=contact,
            email=email,
            image=image if image else None
        )
        teacher.save()
        return redirect("all-teachers")
    return render(request,"index.html",{'teacher':teacher})

def delete_teacher(request, id):
    teacher = Teacher.objects.filter(id=id)
    teacher.delete()
    return redirect("all-teachers")

# this are students 
# add students
def add_student(request):
    if request.method == "POST":
        name = request.POST.get('name')
        age = request.POST.get('age')
        contact = request.POST.get('contact')
        email = request.POST.get('email')
        image = request.FILES.get('image')

        student = Student(
            name=name,
            age=age,
            contact=contact,
            email=email,
            image=image if image else None
        )
        student.save()
        return redirect("all-students")

    return render(request, "add_student.html")

#update student
def update_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST.get('name')
        student.age = request.POST.get('age')
        student.contact = request.POST.get('contact')
        student.email = request.POST.get('email')
        if request.FILES.get('image'):
            student.image = request.FILES.get('image')

        student.save()
        return redirect("all-students")

    return render(request, "update_student.html", {"student": student})

#delete student
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect("all-students")
