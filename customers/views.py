
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm
from django.db.models import Q
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.decorators import login_required


# READ: Display all students
# def student_list(request):
#     students = Student.objects.all()

#     return render(request, 'customers/student_list.html', {
#         'students': students
#     })

# READ: Display all students with search functionality
@login_required
def student_list(request):
    query = request.GET.get('search', '')

    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(course__icontains=query)
        )

    return render(request, 'customers/student_list.html', {
        'students': students,
        'query': query
    })

# CREATE: Add a new student
@login_required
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
@login_required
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
@login_required
def student_delete(request, pk):

    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(request, 'customers/student_confirm_delete.html', {
        'student': student
    })
 

# DETAIL: Display one student's information
@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)

    return render(request, 'customers/student_detail.html', {
        'student': student
    })


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('student_list')
    else:
        form = UserCreationForm()

    return render(request, 'customers/register.html', {
        'form': form
    })


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            return redirect('student_list')
    else:
        form = AuthenticationForm()

    return render(request, 'customers/login.html', {
        'form': form
    })


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('student_list')
