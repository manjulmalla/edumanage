"""Views for the assignments app."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AssignmentForm, GradeSubmissionForm, SubmissionForm
from .models import Assignment, Submission
from courses.models import Course
from students.models import Student


@login_required
def assignment_list(request):
    """List assignments with search."""
    query = request.GET.get("q", "")
    qs = Assignment.objects.select_related(
        "course", "teacher__user"
    ).all()
    if query:
        qs = qs.filter(
            Q(title__icontains=query) | Q(course__code__icontains=query)
        )
    paginator = Paginator(qs, 15)
    page = paginator.get_page(request.GET.get("page"))
    return render(
        request, "assignments/assignment_list.html",
        {"assignments": page, "query": query},
    )


@login_required
def assignment_detail(request, pk):
    """Show assignment with submissions."""
    assignment = get_object_or_404(
        Assignment.objects.select_related("course", "teacher__user"), pk=pk
    )
    submissions = assignment.submissions.select_related("student__user").all()
    return render(
        request, "assignments/assignment_detail.html",
        {"assignment": assignment, "submissions": submissions},
    )


@login_required
def assignment_create(request):
    """Create an assignment."""
    if request.method == "POST":
        form = AssignmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Assignment created.")
            return redirect("assignments:assignment_list")
    else:
        form = AssignmentForm()
    return render(
        request, "assignments/assignment_form.html",
        {"form": form, "title": "Create Assignment"},
    )


@login_required
def assignment_update(request, pk):
    """Update an assignment."""
    assignment = get_object_or_404(Assignment, pk=pk)
    if request.method == "POST":
        form = AssignmentForm(request.POST, instance=assignment)
        if form.is_valid():
            form.save()
            messages.success(request, "Assignment updated.")
            return redirect("assignments:assignment_list")
    else:
        form = AssignmentForm(instance=assignment)
    return render(
        request, "assignments/assignment_form.html",
        {"form": form, "title": "Edit Assignment"},
    )


@login_required
def assignment_delete(request, pk):
    """Delete an assignment."""
    assignment = get_object_or_404(Assignment, pk=pk)
    if request.method == "POST":
        assignment.delete()
        messages.success(request, "Assignment deleted.")
        return redirect("assignments:assignment_list")
    return render(
        request, "assignments/assignment_confirm_delete.html",
        {"assignment": assignment},
    )


@login_required
def submit_assignment(request, pk):
    """Student submits an assignment file."""
    assignment = get_object_or_404(Assignment, pk=pk)
    student = getattr(request.user, "student_profile", None)
    if not student:
        messages.error(request, "Only students can submit assignments.")
        return redirect("assignments:assignment_list")
    if request.method == "POST":
        form = SubmissionForm(request.POST, request.FILES)
        if form.is_valid():
            submission, _ = Submission.objects.update_or_create(
                assignment=assignment, student=student,
                defaults={"file": form.cleaned_data["file"]},
            )
            messages.success(request, "Assignment submitted.")
            return redirect("assignments:assignment_detail", pk=pk)
    else:
        form = SubmissionForm()
    return render(
        request, "assignments/submit_assignment.html",
        {"form": form, "assignment": assignment},
    )


@login_required
def grade_submission(request, pk):
    """Teacher grades a submission."""
    submission = get_object_or_404(
        Submission.objects.select_related("assignment", "student__user"), pk=pk
    )
    if request.method == "POST":
        form = GradeSubmissionForm(request.POST, instance=submission)
        if form.is_valid():
            form.save()
            messages.success(request, "Submission graded.")
            return redirect(
                "assignments:assignment_detail",
                pk=submission.assignment_id,
            )
    else:
        form = GradeSubmissionForm(instance=submission)
    return render(
        request, "assignments/grade_submission.html",
        {"form": form, "submission": submission},
    )
