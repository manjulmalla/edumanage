"""Views for the courses app."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CourseForm
from .models import Course


@login_required
def course_list(request):
    """List courses with search."""
    query = request.GET.get("q", "")
    qs = Course.objects.select_related(
        "department", "teacher__user"
    ).all()
    if query:
        qs = qs.filter(
            Q(code__icontains=query)
            | Q(title__icontains=query)
            | Q(semester__icontains=query)
        )
    paginator = Paginator(qs, 15)
    page = paginator.get_page(request.GET.get("page"))
    return render(
        request, "courses/course_list.html",
        {"courses": page, "query": query},
    )


@login_required
def course_detail(request, pk):
    """Show a course with enrolled students."""
    course = get_object_or_404(
        Course.objects.select_related("department", "teacher__user"), pk=pk
    )
    students = course.enrollments.select_related(
        "student__user"
    ).all()
    return render(
        request, "courses/course_detail.html",
        {"course": course, "students": students},
    )


@login_required
def course_create(request):
    """Create a course."""
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Course added successfully.")
            return redirect("courses:course_list")
    else:
        form = CourseForm()
    return render(
        request, "courses/course_form.html",
        {"form": form, "title": "Add Course"},
    )


@login_required
def course_update(request, pk):
    """Update a course."""
    course = get_object_or_404(Course, pk=pk)
    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, "Course updated successfully.")
            return redirect("courses:course_list")
    else:
        form = CourseForm(instance=course)
    return render(
        request, "courses/course_form.html",
        {"form": form, "title": "Edit Course"},
    )


@login_required
def course_delete(request, pk):
    """Delete a course."""
    course = get_object_or_404(Course, pk=pk)
    if request.method == "POST":
        course.delete()
        messages.success(request, "Course deleted successfully.")
        return redirect("courses:course_list")
    return render(
        request, "courses/course_confirm_delete.html",
        {"course": course},
    )
