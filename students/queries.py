from django.db.models import Q

from .models import Student

SORT_OPTIONS = {
    "name": "full_name", "-name": "-full_name", "newest": "-joined_at",
    "oldest": "joined_at", "roll": "roll_number",
}


def filtered_students(form):
    """Apply search, filters and a whitelisted sort."""
    students = Student.objects.select_related("department")
    sort = "name"
    if form.is_valid():
        data = form.cleaned_data
        if data["q"]:
            q = data["q"]
            students = students.filter(
                Q(full_name__icontains=q) | Q(email__icontains=q) | Q(roll_number__icontains=q))
        if data["department"]:
            students = students.filter(department=data["department"])
        if data["status"]:
            students = students.filter(is_active=(data["status"] == "active"))
        sort = data["sort"] or "name"
    return students.order_by(SORT_OPTIONS[sort], "id")