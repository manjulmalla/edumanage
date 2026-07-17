"""Views for the examinations app."""
from datetime import date

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ExamResultForm, ExaminationForm, ExamScheduleForm
from .models import ExamResult, Examination, ExamSchedule


@login_required
def examination_list(request):
    """List examinations with search."""
    query = request.GET.get("q", "")
    qs = Examination.objects.select_related("course__department").all()
    if query:
        qs = qs.filter(
            Q(title__icontains=query) | Q(course__code__icontains=query)
        )
    paginator = Paginator(qs, 15)
    page = paginator.get_page(request.GET.get("page"))
    upcoming = Examination.objects.filter(date__gte=date.today()).order_by(
        "date"
    )[:5]
    return render(
        request, "examinations/examination_list.html",
        {"examinations": page, "query": query, "upcoming": upcoming},
    )


@login_required
def examination_detail(request, pk):
    """Show an exam with its schedule and results."""
    exam = get_object_or_404(
        Examination.objects.select_related("course__department"), pk=pk
    )
    schedules = exam.schedules.select_related("course").all()
    results = exam.results.select_related("student__user").all()
    return render(
        request, "examinations/examination_detail.html",
        {"exam": exam, "schedules": schedules, "results": results},
    )


@login_required
def examination_create(request):
    """Create an examination."""
    if request.method == "POST":
        form = ExaminationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Examination created.")
            return redirect("examinations:examination_list")
    else:
        form = ExaminationForm()
    return render(
        request, "examinations/examination_form.html",
        {"form": form, "title": "Create Exam"},
    )


@login_required
def examination_update(request, pk):
    """Update an examination."""
    exam = get_object_or_404(Examination, pk=pk)
    if request.method == "POST":
        form = ExaminationForm(request.POST, instance=exam)
        if form.is_valid():
            form.save()
            messages.success(request, "Examination updated.")
            return redirect("examinations:examination_list")
    else:
        form = ExaminationForm(instance=exam)
    return render(
        request, "examinations/examination_form.html",
        {"form": form, "title": "Edit Exam"},
    )


@login_required
def examination_delete(request, pk):
    """Delete an examination."""
    exam = get_object_or_404(Examination, pk=pk)
    if request.method == "POST":
        exam.delete()
        messages.success(request, "Examination deleted.")
        return redirect("examinations:examination_list")
    return render(
        request, "examinations/examination_confirm_delete.html",
        {"exam": exam},
    )


@login_required
def exam_schedule_create(request, pk):
    """Add a schedule entry to an exam."""
    exam = get_object_or_404(Examination, pk=pk)
    if request.method == "POST":
        form = ExamScheduleForm(request.POST, initial={"examination": exam})
        if form.is_valid():
            form.save()
            messages.success(request, "Schedule added.")
            return redirect("examinations:examination_detail", pk=pk)
    else:
        form = ExamScheduleForm(initial={"examination": exam})
    return render(
        request, "examinations/exam_schedule_form.html",
        {"form": form, "exam": exam},
    )


@login_required
def exam_result_create(request):
    """Enter an exam result."""
    if request.method == "POST":
        form = ExamResultForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Result recorded.")
            return redirect("examinations:examination_list")
    else:
        form = ExamResultForm()
    return render(
        request, "examinations/exam_result_form.html", {"form": form}
    )
