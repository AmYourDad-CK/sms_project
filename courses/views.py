from django.contrib import messages
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from config.utils import handle_form, paginate
from .forms import CourseForm, CourseSearchForm, EnrollmentForm
from .models import Course, Enrollment

SORT_OPTIONS = {
    "title": "title", "code": "code", "credits": "credit_hours",
    "newest": "-id", "popular": "-enrollment_count",
}


def _course_url(course):
    return reverse("courses:detail", args=[course.pk])


def _enrollments_url(enrollment=None):
    return reverse("courses:enrollment_list")


def course_list(request):
    form = CourseSearchForm(request.GET or None)
    courses = Course.objects.select_related("department").annotate(
        enrollment_count=Count("enrollments"))
    sort = "title"
    if form.is_valid():
        data = form.cleaned_data
        if data["q"]:
            courses = courses.filter(
                Q(title__icontains=data["q"]) | Q(code__icontains=data["q"]))
        if data["department"]:
            courses = courses.filter(department=data["department"])
        sort = data["sort"] or "title"
    context = paginate(request, courses.order_by(SORT_OPTIONS[sort], "id"))
    context["form"] = form
    return render(request, "courses/course_list.html", context)


def course_detail(request, pk):
    course = get_object_or_404(Course.objects.select_related("department"), pk=pk)
    enrollments = course.enrollments.select_related("student").order_by("student__full_name")
    return render(request, "courses/course_detail.html",
                  {"course": course, "enrollments": enrollments})


def course_create(request):
    return handle_form(request, CourseForm, "courses/course_form.html", "Add Course",
                       reverse("courses:list"), _course_url)


def course_update(request, pk):
    course = get_object_or_404(Course, pk=pk)
    return handle_form(request, CourseForm, "courses/course_form.html", "Edit Course",
                       _course_url(course), _course_url, course)


def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == "POST":
        title = course.title
        course.delete()
        messages.success(request, f"Course {title} was deleted.")
        return redirect("courses:list")
    return render(request, "courses/course_confirm_delete.html", {
        "object_name": course.title,
        "cancel_url": _course_url(course),
        "enrollment_count": course.enrollments.count(),
    })


def enrollment_list(request):
    q = request.GET.get("q", "").strip()
    status = request.GET.get("status", "")
    enrollments = Enrollment.objects.select_related("student", "course").order_by(
        "-enrolled_at", "-id")
    if q:
        enrollments = enrollments.filter(
            Q(student__full_name__icontains=q) | Q(course__code__icontains=q))
    if status in Enrollment.Status.values:
        enrollments = enrollments.filter(status=status)
    context = paginate(request, enrollments)
    context.update(q=q, status=status, statuses=Enrollment.Status.choices)
    return render(request, "courses/enrollment_list.html", context)


def enrollment_create(request):
    return handle_form(request, EnrollmentForm, "courses/enrollment_form.html",
                       "Add Enrollment", _enrollments_url(), _enrollments_url)


def enrollment_update(request, pk):
    enrollment = get_object_or_404(Enrollment, pk=pk)
    return handle_form(request, EnrollmentForm, "courses/enrollment_form.html",
                       "Edit Enrollment", _enrollments_url(), _enrollments_url, enrollment)


def enrollment_delete(request, pk):
    enrollment = get_object_or_404(
        Enrollment.objects.select_related("student", "course"), pk=pk)
    name = f"{enrollment.student.full_name} in {enrollment.course.code}"
    if request.method == "POST":
        enrollment.delete()
        messages.success(request, f"Enrollment of {name} was deleted.")
        return redirect("courses:enrollment_list")
    return render(request, "courses/enrollment_confirm_delete.html",
                  {"object_name": name, "cancel_url": _enrollments_url()})