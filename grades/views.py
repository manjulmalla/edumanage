"""Views for the grades app."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import GradeForm, PublishGradesForm
from .models import Grade
from students.models import Student


@login_required
def grade_list(request):
    """List grades."""
    grades = Grade.objects.select_related(
        "student__user", "course", "exam"
    ).all()[:100]
    return render(request, "grades/grade_list.html", {"grades": grades})


@login_required
def grade_create(request):
    """Create a grade."""
    if request.method == "POST":
        form = GradeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Grade recorded.")
            return redirect("grades:grade_list")
    else:
        form = GradeForm()
    return render(
        request, "grades/grade_form.html", {"form": form, "title": "Enter Marks"}
    )


@login_required
def grade_update(request, pk):
    """Update a grade."""
    grade = get_object_or_404(Grade, pk=pk)
    if request.method == "POST":
        form = GradeForm(request.POST, instance=grade)
        if form.is_valid():
            form.save()
            messages.success(request, "Grade updated.")
            return redirect("grades:grade_list")
    else:
        form = GradeForm(instance=grade)
    return render(
        request, "grades/grade_form.html", {"form": form, "title": "Edit Marks"}
    )


@login_required
def grade_delete(request, pk):
    """Delete a grade."""
    grade = get_object_or_404(Grade, pk=pk)
    if request.method == "POST":
        grade.delete()
        messages.success(request, "Grade deleted.")
        return redirect("grades:grade_list")
    return render(
        request, "grades/grade_confirm_delete.html", {"grade": grade}
    )


@login_required
def publish_grades(request):
    """Publish all grades for a course."""
    if request.method == "POST":
        form = PublishGradesForm(request.POST)
        if form.is_valid():
            course = form.cleaned_data["course"]
            updated = Grade.objects.filter(
                course=course, is_published=False
            ).update(is_published=True)
            messages.success(request, f"{updated} grades published for {course}.")
            return redirect("grades:grade_list")
    else:
        form = PublishGradesForm()
    return render(request, "grades/publish_grades.html", {"form": form})


@login_required
def result_card(request, pk):
    """Show a student's result card with CGPA."""
    student = get_object_or_404(Student, pk=pk)
    grades = Grade.objects.filter(
        student=student, is_published=True
    ).select_related("course", "exam")
    cgpa = Grade.calculate_cgpa(student)
    return render(
        request, "grades/result_card.html",
        {"student": student, "grades": grades, "cgpa": cgpa},
    )


@login_required
def transcript(request, pk):
    """Student transcript (all published grades)."""
    student = get_object_or_404(Student, pk=pk)
    grades = Grade.objects.filter(
        student=student, is_published=True
    ).select_related("course", "exam")
    cgpa = Grade.calculate_cgpa(student)
    return render(
        request, "grades/transcript.html",
        {"student": student, "grades": grades, "cgpa": cgpa},
    )
