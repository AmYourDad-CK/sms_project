from django import forms

INPUT = ("block w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm "
         "focus:outline-none focus:ring-2 focus:ring-indigo-200")


class TailwindFormMixin:
    """Add Tailwind classes to every widget."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if not isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs["class"] = INPUT