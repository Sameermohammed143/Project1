from django.urls import path
from . import views

urlpatterns = [
    #teachers urls
    path('',views.teacher_list,name="all-teachers"),
    path('add_teacher/',views.add_teacher, name='addteacher'),
    path('update-teacher/<str:id>',views.update_teacher,name='update'),
    path('deletes-teacher/<str:id>',views.delete_teacher,name="delete"),


    #students urls
    path('students/', views.student_list, name="all-students"),
    path('add_student/', views.add_student, name="addstudent"),
    path('update-student/<str:id>/', views.update_student, name="update-student"),
    path('delete-student/<str:id>/', views.delete_student, name="delete-student"),
]