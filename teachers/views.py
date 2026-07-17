"""Views for the teachers app."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TeacherForm
from .models import Teacher


@login_required
def teacher_list(request):
    """List teachers with search."""
    query = request.GET.get("q", "")
    qs = Teacher.objects.select_related("user", "department").all()
    if query:
        qs = qs.filter(
            Q(user__first_name__icontains=query)
            | Q(user__last_name__icontains=query)
            | Q(teacher_id__icontains=query)
            | Q(department__name__icontains=query)
        )
    paginator = Paginator(qs, 15)
    page = paginator.get_page(request.GET.get("page"))
    return render(
        request, "teachers/teacher_list.html",
        {"teachers": page, "query": query},
    )


@login_required
def teacher_detail(request, pk):
    """Show a teacher profile with assigned courses."""
    teacher = get_object_or_404(
        Teacher.objects.select_related("user", "department"), pk=pk
    )
    courses = teacher.courses.select_related("department").all()
    return render(
        request, "teachers/teacher_detail.html",
        {"teacher": teacher, "courses": courses},
    )


@login_required
def teacher_create(request):
    """Create a teacher profile (links to existing user)."""
    if request.method == "POST":
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Teacher added successfully.")
            return redirect("teachers:teacher_list")
    else:
        form = TeacherForm()
    return render(
        request, "teachers/teacher_form.html",
        {"form": form, "title": "Add Teacher"},
    )


@login_required
def teacher_update(request, pk):
    """Update a teacher profile."""
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == "POST":
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
            messages.success(request, "Teacher updated successfully.")
            return redirect("teachers:teacher_list")
    else:
        form = TeacherForm(instance=teacher)
    return render(
        request, "teachers/teacher_form.html",
        {"form": form, "title": "Edit Teacher"},
    )


@login_required
def teacher_delete(request, pk):
    """Delete a teacher profile."""
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == "POST":
        teacher.delete()
        messages.success(request, "Teacher deleted successfully.")
        return redirect("teachers:teacher_list")
    return render(
        request, "teachers/teacher_confirm_delete.html",
        {"teacher": teacher},
    )
