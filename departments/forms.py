from django import forms

from config.forms import TailwindFormMixin
from .models import Department


class DepartmentForm(TailwindFormMixin, forms.ModelForm):
    class Meta:
        model = Department
        fields = ["name", "code", "description"]

    def _unique(self, field):
        value = self.cleaned_data[field].strip()
        others = Department.objects.exclude(pk=self.instance.pk)
        if others.filter(**{f"{field}__iexact": value}).exists():
            raise forms.ValidationError(f"A department with this {field} already exists.")
        return value

    def clean_name(self):
        return self._unique("name")

    def clean_code(self):
        return self._unique("code")