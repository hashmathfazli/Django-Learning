
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm


# READ: Display all students
def student_list(request):
    students = Student.objects.all()

    return render(request, 'customers/student_list.html', {
        'students': students
    })


# CREATE: Add a new student
def student_create(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm()

    return render(request, 'customers/student_form.html', {
        'form': form
    })


# UPDATE: Edit an existing student
def student_update(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    else:
        form = StudentForm(instance=student)

    return render(request, 'customers/student_form.html', {
        'form': form
    })


# DELETE: Remove a student
def student_delete(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(request, 'customers/student_confirm_delete.html', {
        'student': student
    })

# HOME: Display the homepage
def home(request):

    name = "Hashmath"
    age = 21
    course = "Artificial Intelligence"

    is_student = True

    skills = ["Python", "Django", "Machine Learning"]

    context = {
        'name': name,
        'age': age,
        'course': course,
        'is_student': is_student,
        'skills': skills
    }

    return render(request, 'customers/home.html', context)
