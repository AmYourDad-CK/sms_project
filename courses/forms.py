from django import forms

from config.forms import INPUT, TailwindFormMixin
from departments.models import Department
from students.models import Student
from .models import Course, Enrollment


class CourseForm(TailwindFormMixin, forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title", "code", "department", "credit_hours"]

    def clean_code(self):
        code = self.cleaned_data["code"].strip()
        if Course.objects.exclude(pk=self.instance.pk).filter(code__iexact=code).exists():
            raise forms.ValidationError("A course with this code already exists.")
        return code

    def clean_credit_hours(self):
        hours = self.cleaned_data["credit_hours"]
        if not 1 <= hours <= 6:
            raise forms.ValidationError("Credit hours must be between 1 and 6.")
        return hours


class EnrollmentForm(TailwindFormMixin, forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ["student", "course", "status"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["student"].queryset = Student.objects.filter(
            is_active=True).order_by("full_name")
        self.fields["course"].queryset = Course.objects.order_by("code")


class CourseSearchForm(forms.Form):
    SORT_CHOICES = [("title", "Title"), ("code", "Code"), ("credits", "Credit hours"),
                    ("newest", "Newest"), ("popular", "Most popular")]

    q = forms.CharField(required=False, label="Search",
        widget=forms.TextInput(attrs={"class": INPUT, "placeholder": "Title or code"}))
    department = forms.ModelChoiceField(
        queryset=Department.objects.order_by("name"), required=False,
        empty_label="All departments", widget=forms.Select(attrs={"class": INPUT}))
    sort = forms.ChoiceField(choices=SORT_CHOICES, required=False,
        widget=forms.Select(attrs={"class": INPUT}))