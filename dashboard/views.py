"""Views for the dashboard app (home + dashboard)."""
from datetime import date, timedelta

from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum
from django.shortcuts import render

from accounts.models import User
from attendance.models import Attendance
from courses.models import Course
from examinations.models import Examination
from fees.models import Invoice, Payment
from notices.models import Notice
from students.models import Student
from teachers.models import Teacher


@login_required
def dashboard(request):
    """Main dashboard with summary cards and charts."""
    total_students = Student.objects.count()
    total_teachers = Teacher.objects.count()
    total_courses = Course.objects.count()

    today = date.today()
    today_attendance = Attendance.objects.filter(date=today).count()
    today_present = Attendance.objects.filter(
        date=today, status__in=["present", "late"]
    ).count()

    upcoming_exams = Examination.objects.filter(
        date__gte=today
    ).order_by("date")[:5]

    recent_notices = Notice.objects.all()[:5]

    fees_collected = Payment.objects.aggregate(
        total=Sum("amount")
    )["total"] or 0
    pending_fees = Invoice.objects.filter(is_paid=False).count()

    # Student growth (last 6 months)
    months = []
    student_growth = []
    for i in range(5, -1, -1):
        month = today.replace(day=1) - timedelta(days=30 * i)
        months.append(month.strftime("%b"))
        count = Student.objects.filter(
            created_at__year=month.year,
            created_at__month=month.month,
        ).count()
        student_growth.append(count)

    # Attendance last 7 days
    att_labels = []
    att_present = []
    for i in range(6, -1, -1):
        day = today - timedelta(days=i)
        att_labels.append(day.strftime("%a"))
        total = Attendance.objects.filter(date=day).count()
        present = Attendance.objects.filter(
            date=day, status__in=["present", "late"]
        ).count()
        att_present.append(round((present / total * 100) if total else 0, 1))

    context = {
        "total_students": total_students,
        "total_teachers": total_teachers,
        "total_courses": total_courses,
        "today_attendance": today_attendance,
        "today_present": today_present,
        "upcoming_exams": upcoming_exams,
        "recent_notices": recent_notices,
        "fees_collected": fees_collected,
        "pending_fees": pending_fees,
        "att_labels": att_labels,
        "att_present": att_present,
        "growth_labels": months,
        "growth_data": student_growth,
    }
    return render(request, "dashboard/dashboard.html", context)


def home(request):
    """Public landing page."""
    if request.user.is_authenticated:
        return dashboard(request)
    return render(request, "dashboard/home.html")
