from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import StudentForm, StudentSearchForm
from .models import Student
from .queries import filtered_students


class StudentListView(ListView):
    template_name = "students/student_list.html"
    context_object_name = "students"
    paginate_by = 10

    def get_queryset(self):
        self.form = StudentSearchForm(self.request.GET or None)
        return filtered_students(self.form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        page_obj, paginator = context["page_obj"], context["paginator"]
        params = self.request.GET.copy()
        params.pop("page", None)
        query = params.urlencode()
        context.update(
            form=self.form,
            total_students=paginator.count,
            querystring=f"{query}&" if query else "",
            page_range=list(paginator.get_elided_page_range(
                page_obj.number, on_each_side=2, on_ends=1)),
        )
        return context


class StudentDetailView(DetailView):
    model = Student
    context_object_name = "student"

    def get_queryset(self):
        return Student.objects.select_related("department")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["enrollments"] = self.object.enrollments.select_related(
            "course").order_by("-enrolled_at")
        return context


class StudentCreateView(SuccessMessageMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"
    success_url = reverse_lazy("students:list")
    success_message = "Student %(full_name)s was created successfully."
    extra_context = {"title": "Add Student", "cancel_url": reverse_lazy("students:list")}


class StudentUpdateView(SuccessMessageMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"
    success_message = "Student %(full_name)s was updated successfully."

    def get_success_url(self):
        return reverse("students:detail", args=[self.object.pk])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(title="Edit Student", cancel_url=self.get_success_url())
        return context


class StudentDeleteView(DeleteView):
    model = Student
    template_name = "students/student_confirm_delete.html"
    success_url = reverse_lazy("students:list")

    def form_valid(self, form):
        messages.success(self.request, f"Student {self.object.full_name} was deleted.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(object_name=self.object.full_name,
                       cancel_url=reverse("students:detail", args=[self.object.pk]))
        return context
