#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()

from departments.models import Department
from students.models import Student
from courses.models import Course, Enrollment

Department.objects.count(), Student.objects.count()   # at least (4, 20)
Course.objects.count(), Enrollment.objects.count()    # at least (8, 25)

d = Department.objects.first()
d.students.count(), d.courses.count()                  # reverse relations via related_name
