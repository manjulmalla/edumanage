"""Views for the departments app."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import DepartmentForm
from .models import Department


@login_required
def department_list(request):
    """List departments with search."""
    query = request.GET.get("q", "")
    qs = Department.objects.all()
    if query:
        qs = qs.filter(Q(name__icontains=query) | Q(code__icontains=query))
    qs = qs.order_by("name")
    paginator = Paginator(qs, 15)
    page = paginator.get_page(request.GET.get("page"))
    return render(
        request,
        "departments/department_list.html",
        {"departments": page, "query": query},
    )


@login_required
def department_detail(request, pk):
    """Show a department with teachers and courses."""
    department = get_object_or_404(Department, pk=pk)
    teachers = department.teachers.select_related("user").all()
    courses = department.courses.select_related("teacher").all()
    return render(
        request,
        "departments/department_detail.html",
        {
            "department": department,
            "teachers": teachers,
            "courses": courses,
        },
    )


@login_required
def department_create(request):
    """Create a department."""
    if request.method == "POST":
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Department created successfully.")
            return redirect("departments:department_list")
    else:
        form = DepartmentForm()
    return render(
        request, "departments/department_form.html",
        {"form": form, "title": "Add Department"},
    )


@login_required
def department_update(request, pk):
    """Update a department."""
    department = get_object_or_404(Department, pk=pk)
    if request.method == "POST":
        form = DepartmentForm(request.POST, instance=department)
        if form.is_valid():
            form.save()
            messages.success(request, "Department updated successfully.")
            return redirect("departments:department_list")
    else:
        form = DepartmentForm(instance=department)
    return render(
        request, "departments/department_form.html",
        {"form": form, "title": "Edit Department"},
    )


@login_required
def department_delete(request, pk):
    """Delete a department."""
    department = get_object_or_404(Department, pk=pk)
    if request.method == "POST":
        department.delete()
        messages.success(request, "Department deleted successfully.")
        return redirect("departments:department_list")
    return render(
        request, "departments/department_confirm_delete.html",
        {"department": department},
    )
