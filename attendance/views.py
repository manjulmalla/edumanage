"""Views for the attendance app."""
from datetime import date

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AttendanceForm, BulkAttendanceForm, TeacherAttendanceForm
from .models import Attendance, TeacherAttendance
from courses.models import Course
from students.models import Student


@login_required
def attendance_list(request):
    """List attendance with search and filters."""
    query = request.GET.get("q", "")
    course_id = request.GET.get("course", "")
    qs = Attendance.objects.select_related(
        "student__user", "course", "teacher__user"
    ).all()
    if course_id:
        qs = qs.filter(course_id=course_id)
    if query:
        qs = qs.filter(
            Q(student__user__first_name__icontains=query)
            | Q(student__user__last_name__icontains=query)
            | Q(student__student_id__icontains=query)
        )
    paginator = Paginator(qs, 15)
    page = paginator.get_page(request.GET.get("page"))
    courses = Course.objects.all()
    return render(
        request, "attendance/attendance_list.html",
        {
            "attendances": page, "query": query, "courses": courses,
            "selected_course": course_id,
        },
    )


@login_required
def attendance_create(request):
    """Create a single attendance record."""
    if request.method == "POST":
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Attendance recorded.")
            return redirect("attendance:attendance_list")
    else:
        form = AttendanceForm()
    return render(
        request, "attendance/attendance_form.html",
        {"form": form, "title": "Mark Attendance"},
    )


@login_required
def attendance_bulk(request):
    """Bulk mark attendance for all students in a course on a date."""
    if request.method == "POST":
        form = BulkAttendanceForm(request.POST)
        if form.is_valid():
            course = form.cleaned_data["course"]
            att_date = form.cleaned_data["date"]
            students = Student.objects.filter(department=course.department)
            for student in students:
                Attendance.objects.update_or_create(
                    student=student, course=course, date=att_date,
                    defaults={"status": "present", "teacher": course.teacher},
                )
            messages.success(
                request, "Bulk attendance marked for all students."
            )
            return redirect("attendance:attendance_list")
    else:
        form = BulkAttendanceForm()
    return render(
        request, "attendance/attendance_bulk.html", {"form": form}
    )


@login_required
def attendance_report(request):
    """Student attendance report aggregated per student."""
    course_id = request.GET.get("course", "")
    qs = Student.objects.select_related("user", "department").all()
    if course_id:
        qs = qs.filter(department__courses=course_id)
    reports = []
    for student in qs[:100]:
        total = Attendance.objects.filter(student=student).count()
        present = Attendance.objects.filter(
            student=student, status__in=["present", "late"]
        ).count()
        reports.append(
            {
                "student": student,
                "total": total,
                "present": present,
                "percentage": Attendance.attendance_percentage(student),
            }
        )
    return render(
        request, "attendance/attendance_report.html",
        {"reports": reports, "courses": Course.objects.all(),
         "selected_course": course_id},
    )


@login_required
def attendance_update(request, pk):
    """Update an attendance record."""
    attendance = get_object_or_404(Attendance, pk=pk)
    if request.method == "POST":
        form = AttendanceForm(request.POST, instance=attendance)
        if form.is_valid():
            form.save()
            messages.success(request, "Attendance updated.")
            return redirect("attendance:attendance_list")
    else:
        form = AttendanceForm(instance=attendance)
    return render(
        request, "attendance/attendance_form.html",
        {"form": form, "title": "Edit Attendance"},
    )


@login_required
def attendance_delete(request, pk):
    """Delete an attendance record."""
    attendance = get_object_or_404(Attendance, pk=pk)
    if request.method == "POST":
        attendance.delete()
        messages.success(request, "Attendance deleted.")
        return redirect("attendance:attendance_list")
    return render(
        request, "attendance/attendance_confirm_delete.html",
        {"attendance": attendance},
    )


@login_required
def teacher_attendance(request):
    """List teacher attendance."""
    records = TeacherAttendance.objects.select_related("teacher__user").all()
    return render(
        request, "attendance/teacher_attendance.html",
        {"records": records},
    )


@login_required
def teacher_attendance_create(request):
    """Create teacher attendance."""
    if request.method == "POST":
        form = TeacherAttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Teacher attendance recorded.")
            return redirect("attendance:teacher_attendance")
    else:
        form = TeacherAttendanceForm()
    return render(
        request, "attendance/teacher_attendance_form.html",
        {"form": form},
    )
