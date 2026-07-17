"""Views for the classes app."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ClassRoomForm, TimetableForm
from .models import ClassRoom, Timetable


@login_required
def classroom_list(request):
    """List classrooms."""
    classrooms = ClassRoom.objects.select_related(
        "department", "class_teacher__user"
    ).all()
    return render(
        request, "classes/classroom_list.html", {"classrooms": classrooms}
    )


@login_required
def classroom_detail(request, pk):
    """Show a classroom with students and timetable."""
    classroom = get_object_or_404(
        ClassRoom.objects.select_related("department", "class_teacher__user"),
        pk=pk,
    )
    students = classroom.students.select_related("user").all()
    timetable = classroom.timetable.select_related("teacher__user").all()
    return render(
        request, "classes/classroom_detail.html",
        {
            "classroom": classroom, "students": students,
            "timetable": timetable,
        },
    )


@login_required
def classroom_create(request):
    """Create a classroom."""
    if request.method == "POST":
        form = ClassRoomForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Class created successfully.")
            return redirect("classes:classroom_list")
    else:
        form = ClassRoomForm()
    return render(
        request, "classes/classroom_form.html",
        {"form": form, "title": "Create Class"},
    )


@login_required
def classroom_update(request, pk):
    """Update a classroom."""
    classroom = get_object_or_404(ClassRoom, pk=pk)
    if request.method == "POST":
        form = ClassRoomForm(request.POST, instance=classroom)
        if form.is_valid():
            form.save()
            messages.success(request, "Class updated successfully.")
            return redirect("classes:classroom_list")
    else:
        form = ClassRoomForm(instance=classroom)
    return render(
        request, "classes/classroom_form.html",
        {"form": form, "title": "Edit Class"},
    )


@login_required
def classroom_delete(request, pk):
    """Delete a classroom."""
    classroom = get_object_or_404(ClassRoom, pk=pk)
    if request.method == "POST":
        classroom.delete()
        messages.success(request, "Class deleted successfully.")
        return redirect("classes:classroom_list")
    return render(
        request, "classes/classroom_confirm_delete.html",
        {"classroom": classroom},
    )


@login_required
def timetable_create(request, pk):
    """Add a timetable entry to a classroom."""
    classroom = get_object_or_404(ClassRoom, pk=pk)
    if request.method == "POST":
        form = TimetableForm(request.POST, initial={"classroom": classroom})
        if form.is_valid():
            form.save()
            messages.success(request, "Timetable entry added.")
            return redirect("classes:classroom_detail", pk=pk)
    else:
        form = TimetableForm(initial={"classroom": classroom})
    return render(
        request, "classes/timetable_form.html",
        {"form": form, "classroom": classroom},
    )


@login_required
def timetable_delete(request, pk):
    """Delete a timetable entry."""
    entry = get_object_or_404(Timetable, pk=pk)
    classroom_pk = entry.classroom_id
    if request.method == "POST":
        entry.delete()
        messages.success(request, "Timetable entry removed.")
    return redirect("classes:classroom_detail", pk=classroom_pk)
