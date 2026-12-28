from functools import wraps

from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme

from .forms import RegistrationForm, StudentForm, StudentSearchForm
from .models import Student

LECTURER_GROUP = "Lecturer"


def role_for(user):
    if user.is_superuser or user.is_staff:
        return "Admin"
    if user.groups.filter(name=LECTURER_GROUP).exists():
        return "Lecturer"
    return "Student"


def role_required(*roles):
    def decorator(view):
        @wraps(view)
        @login_required
        def wrapped(request, *args, **kwargs):
            if role_for(request.user) not in roles:
                messages.error(request, "You do not have permission to do that.")
                return redirect("student_list")
            return view(request, *args, **kwargs)

        return wrapped

    return decorator


@login_required
def student_list(request):
    search_form = StudentSearchForm(request.GET)
    query = ""
    students = Student.objects.all()
    if search_form.is_valid():
        query = search_form.cleaned_data["search"]
        if query:
            students = students.filter(Q(name__icontains=query) | Q(course__icontains=query))
    if role_for(request.user) == "Student":
        students = students.filter(user=request.user)
    students = students.order_by("name", "pk")
    return render(request, "customers/student_list.html", {
        "students": students,
        "search_form": search_form,
        "query": query,
        "role": role_for(request.user),
    })


@role_required("Admin", "Lecturer")
def student_create(request):
    form = StudentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        student = form.save()
        messages.success(request, f"Student {student.name} was added.")
        return redirect("student_detail", pk=student.pk)
    return render(request, "customers/student_form.html", {"form": form, "editing": False})


@role_required("Admin", "Lecturer")
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == "POST" and form.is_valid():
        student = form.save()
        messages.success(request, f"Student {student.name} was updated.")
        return redirect("student_detail", pk=student.pk)
    return render(request, "customers/student_form.html", {"form": form, "editing": True, "student": student})


@role_required("Admin")
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        name = student.name
        student.delete()
        messages.success(request, f"Student {name} was deleted.")
        return redirect("student_list")
    return render(request, "customers/student_confirm_delete.html", {"student": student})


@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    role = role_for(request.user)
    if role == "Student" and student.user_id != request.user.pk:
        messages.error(request, "You can only view your own student record.")
        return redirect("student_list")
    return render(request, "customers/student_detail.html", {
        "student": student,
        "role": role,
    })


def register_view(request):
    if request.user.is_authenticated:
        return redirect("student_list")
    form = RegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Your student account is ready.")
        return redirect("student_list")
    return render(request, "customers/register.html", {"form": form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect("student_list")
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        target = request.POST.get("next") or request.GET.get("next")
        if not target or not url_has_allowed_host_and_scheme(
            target, allowed_hosts={request.get_host()}, require_https=request.is_secure()
        ):
            target = "student_list"
        return redirect(target)
    return render(request, "customers/login.html", {"form": form})


def logout_view(request):
    if request.method == "POST":
        logout(request)
        messages.success(request, "You have been signed out.")
    return redirect("login")
