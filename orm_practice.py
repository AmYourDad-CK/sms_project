"""ORM practice for Week 2.
Run: python manage.py shell -c "from orm_practice import *; print(b1())"
"""
from datetime import date

from django.db import connection, transaction
from django.db.models import Avg, Count, F, Max, Min, Q, Sum
from django.db.models.functions import Coalesce
from django.test.utils import CaptureQueriesContext

from courses.models import Course, Enrollment
from departments.models import Department
from students.models import Student


def count_queries(func):
    """Return how many SQL queries func() ran."""
    with CaptureQueriesContext(connection) as ctx:
        list(func())
    return len(ctx)


# ---------- Basic ----------
def b1():
    """B1 - Retrieve all students."""
    return Student.objects.all()

def b2():
    """B2 - Retrieve only active students."""
    return Student.objects.filter(is_active=True)

def b3():
    """B3 - Students in the department with code CS."""
    return Student.objects.filter(department__code="CS")

def b4():
    """B4 - Students by full name, ties broken by roll number."""
    return Student.objects.order_by("full_name", "roll_number")

def b5():
    """B5 - Students who joined after 1 January of this year."""
    return Student.objects.filter(joined_at__date__gt=date(date.today().year, 1, 1))

def b6(roll_number="CS-001"):
    """B6 - Fetch one student by roll number; handle DoesNotExist."""
    try:
        return Student.objects.get(roll_number=roll_number)
    except Student.DoesNotExist:
        return f"No student found with roll number {roll_number}"

def b7():
    """B7 - Full name contains 'an' (case-insensitive)."""
    return Student.objects.filter(full_name__icontains="an")

def b8():
    """B8 - The 5 most recently joined students."""
    return Student.objects.order_by("-joined_at")[:5]


# ---------- Intermediate ----------
def i1():
    """I1 - Count students in each department (zero included)."""
    return (Department.objects.annotate(student_count=Count("students"))
            .values("name", "student_count").order_by("name"))

def i2():
    """I2 - All courses of the CS department."""
    return Course.objects.filter(department__code="CS")

def i3(course_code="CS101"):
    """I3 - Students enrolled in one specific course, each once."""
    return Student.objects.filter(enrollments__course__code=course_code).distinct()

def i4():
    """I4 - Enrollment count of every course, including zero."""
    return (Course.objects.annotate(total=Count("enrollments"))
            .values("code", "title", "total").order_by("code"))

def i5():
    """I5 - Students with no enrollments."""
    return Student.objects.filter(enrollments__isnull=True)

def i6():
    """I6 - Students with at least one completed enrollment."""
    return Student.objects.filter(
        enrollments__status=Enrollment.Status.COMPLETED).distinct()

def i7():
    """I7 - Departments that have no courses (empty if every one has a course)."""
    return Department.objects.filter(courses__isnull=True)

def i8():
    """I8 - Total credit hours per department."""
    return (Department.objects
            .annotate(total_credits=Coalesce(Sum("courses__credit_hours"), 0))
            .values("name", "total_credits").order_by("name"))


# ---------- Advanced ----------
def a1():
    """A1 - Inactive students OR students in MATH."""
    return Student.objects.filter(Q(is_active=False) | Q(department__code="MATH"))

def a2():
    """A2 - Active, name starts with A, not in CS."""
    return Student.objects.filter(
        Q(is_active=True), Q(full_name__istartswith="A"), ~Q(department__code="CS"))

def a3():
    """A3 - Add 1 credit hour to CS courses in one UPDATE, then revert."""
    courses = Course.objects.filter(department__code="CS")
    with transaction.atomic():
        updated = courses.update(credit_hours=F("credit_hours") + 1)
        print("Rows updated:", updated)
        courses.update(credit_hours=F("credit_hours") - 1)
    return updated

def a4():
    """A4 - Annotate credits_doubled and order by it, descending."""
    return (Course.objects.annotate(credits_doubled=F("credit_hours") * 2)
            .order_by("-credits_doubled").values("code", "credits_doubled"))

def a5():
    """A5 - Count, average, min and max of credit hours."""
    return Course.objects.aggregate(
        count=Count("id"), average=Avg("credit_hours"),
        minimum=Min("credit_hours"), maximum=Max("credit_hours"))

def a6():
    """A6 - Courses with more than 3 enrollments."""
    return Course.objects.annotate(total=Count("enrollments")).filter(total__gt=3)

def a7():
    """A7 - Top 3 courses by enrollments."""
    return (Course.objects.annotate(total=Count("enrollments"))
            .order_by("-total", "code")[:3])

def a8():
    """A8 - Names with department, 1 query (select_related)."""
    return [f"{s.full_name} - {s.department.name}"
            for s in Student.objects.select_related("department")]

def a9():
    """A9 - Each student's course titles in at most 3 queries."""
    students = Student.objects.prefetch_related("enrollments__course")
    return [(s.full_name, [e.course.title for e in s.enrollments.all()])
            for s in students]

def a10():
    """A10 - Reverse ForeignKey queries."""
    department = Department.objects.get(code="CS")
    course = Course.objects.first()
    student = Student.objects.first()
    return {
        "students": department.students.all(),
        "courses": department.courses.all(),
        "course_enrollments": course.enrollments.all(),
        "student_enrollments": student.enrollments.all(),
    }

def a11():
    """A11 - Students with 2 or more non-dropped enrollments."""
    active = Q(enrollments__status__in=[
        Enrollment.Status.ENROLLED, Enrollment.Status.COMPLETED])
    return (Student.objects.annotate(total=Count("enrollments", filter=active))
            .filter(total__gte=2))

def a12():
    """A12 - Average course credit hours per department."""
    return (Course.objects.values("department__name")
            .annotate(average=Avg("credit_hours")).order_by("department__name"))