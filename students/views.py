"""Views for the students app."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student


@login_required
def student_list(request):
    """List students with search and filters."""
    query = request.GET.get("q", "")
    dept = request.GET.get("department", "")
    qs = Student.objects.select_related(
        "user", "department", "classroom"
    ).all()
    if query:
        qs = qs.filter(
            Q(user__first_name__icontains=query)
            | Q(user__last_name__icontains=query)
            | Q(student_id__icontains=query)
            | Q(admission_number__icontains=query)
            | Q(roll_number__icontains=query)
        )
    if dept:
        qs = qs.filter(department__code=dept)
    paginator = Paginator(qs, 15)
    page = paginator.get_page(request.GET.get("page"))
    departments = __import__(
        "departments.models", fromlist=["Department"]
    ).Department.objects.all()
    return render(
        request, "students/student_list.html",
        {
            "students": page, "query": query, "departments": departments,
            "selected_dept": dept,
        },
    )


@login_required
def student_detail(request, pk):
    """Show a student profile page."""
    student = get_object_or_404(
        Student.objects.select_related(
            "user", "department", "classroom"
        ), pk=pk
    )
    from attendance.models import Attendance
    from grades.models import Grade

    attendances = Attendance.objects.filter(student=student)[:10]
    grades = Grade.objects.filter(student=student, is_published=True)[:10]
    attendance_pct = Attendance.attendance_percentage(student)
    return render(
        request, "students/student_detail.html",
        {
            "student": student, "attendances": attendances,
            "grades": grades, "attendance_pct": attendance_pct,
        },
    )


@login_required
def student_create(request):
    """Create a student profile."""
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student added successfully.")
            return redirect("students:student_list")
    else:
        form = StudentForm()
    return render(
        request, "students/student_form.html",
        {"form": form, "title": "Add Student"},
    )


@login_required
def student_update(request, pk):
    """Update a student profile."""
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student updated successfully.")
            return redirect("students:student_list")
    else:
        form = StudentForm(instance=student)
    return render(
        request, "students/student_form.html",
        {"form": form, "title": "Edit Student"},
    )


@login_required
def student_delete(request, pk):
    """Delete a student profile."""
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted successfully.")
        return redirect("students:student_list")
    return render(
        request, "students/student_confirm_delete.html",
        {"student": student},
    )
