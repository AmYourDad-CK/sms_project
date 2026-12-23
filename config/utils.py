from django.contrib import messages
from django.core.paginator import Paginator
from django.shortcuts import redirect, render


def paginate(request, queryset, per_page=10):
    """Return the context needed by includes/pagination.html."""
    paginator = Paginator(queryset, per_page)
    page_obj = paginator.get_page(request.GET.get("page"))
    params = request.GET.copy()
    params.pop("page", None)
    query = params.urlencode()
    return {
        "page_obj": page_obj,
        "page_range": list(paginator.get_elided_page_range(
            page_obj.number, on_each_side=2, on_ends=1)),
        "querystring": f"{query}&" if query else "",
    }


def handle_form(request, form_class, template, title, cancel_url, success_url, instance=None):
    """Shared create/update flow. success_url is a function that receives the saved object."""
    data = request.POST if request.method == "POST" else None
    form = form_class(data, instance=instance)
    if request.method == "POST" and form.is_valid():
        obj = form.save()
        messages.success(request, f"{obj} was saved successfully.")
        return redirect(success_url(obj))
    return render(request, template,
                  {"form": form, "title": title, "cancel_url": cancel_url})