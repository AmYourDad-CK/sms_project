from django.shortcuts import render

from config.utils import paginate
from .forms import StudentSearchForm
from .queries import filtered_students


def student_list(request):
    form = StudentSearchForm(request.GET or None)
    context = paginate(request, filtered_students(form))
    context.update(form=form, total_students=context["page_obj"].paginator.count)
    return render(request, "students/student_list.html", context)
