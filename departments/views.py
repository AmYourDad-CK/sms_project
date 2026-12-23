from django.contrib import messages
from django.db.models import Count, ProtectedError, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from config.utils import handle_form
from .forms import DepartmentForm
from .models import Department

FORM = "departments/department_form.html"


def _detail_url(department):
    return reverse("departments:detail", args=[department.pk])


def department_list(request):
    q = request.GET.get("q", "").strip()
    departments = Department.objects.annotate(
        student_count=Count("students", distinct=True),
        course_count=Count("courses", distinct=True),
    ).order_by("name")
    if q:
        departments = departments.filter(Q(name__icontains=q) | Q(code__icontains=q))
    return render(request, "departments/department_list.html",
                  {"departments": departments, "q": q})


def department_detail(request, pk):
    department = get_object_or_404(Department, pk=pk)
    return render(request, "departments/department_detail.html", {
        "department": department,
        "students": department.students.order_by("full_name"),
        "courses": department.courses.order_by("code"),
    })


def department_create(request):
    return handle_form(request, DepartmentForm, FORM, "Add Department",
                       reverse("departments:list"), _detail_url)


def department_update(request, pk):
    department = get_object_or_404(Department, pk=pk)
    cancel = _detail_url(department)
    return handle_form(request, DepartmentForm, FORM, "Edit Department",
                       cancel, _detail_url, department)


def department_delete(request, pk):
    department = get_object_or_404(Department, pk=pk)
    if request.method == "POST":
        name = department.name
        try:
            department.delete()
        except ProtectedError:
            messages.error(request, f"Cannot delete {name}: students are still assigned to it.")
            return redirect("departments:detail", pk=pk)
        messages.success(request, f"Department {name} was deleted.")
        return redirect("departments:list")
    return render(request, "departments/department_confirm_delete.html", {
        "object_name": department.name,
        "cancel_url": _detail_url(department),
        "student_count": department.students.count(),
        "course_count": department.courses.count(),
    })