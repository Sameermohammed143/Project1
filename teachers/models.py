from django.db import models

# Create your models here.
# this are Teachers model
class Teacher(models.Model):
    name=models.CharField(max_length=100)
    subject=models.CharField(max_length=100)
    contact=models.CharField(max_length=10)
    email=models.EmailField(unique=True)
    image=models.ImageField(upload_to="teachers/",blank=True,null=True)

    def __str__(self):
        return (f"{self.name}--{self.subject}")

#this are students model
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    contact = models.CharField(max_length=10)
    email = models.EmailField(unique=True, null=True, blank=True)  # fixed spelling
    image = models.ImageField(upload_to="students/", blank=True, null=True)

    def __str__(self):
        return f"{self.name} -- {self.contact}"
