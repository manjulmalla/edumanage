"""Views for the notices and notifications apps."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import NoticeForm
from .models import Notice, Notification


@login_required
def notice_list(request):
    """List notices visible to the current user."""
    query = request.GET.get("q", "")
    user = request.user
    audience_filter = Q(audience="all")
    if user.is_student:
        audience_filter |= Q(audience="students")
    if user.is_teacher:
        audience_filter |= Q(audience="teachers")
    if user.is_staff:
        audience_filter |= Q(audience="staff")

    qs = Notice.objects.filter(audience_filter)
    if query:
        qs = qs.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )
    paginator = Paginator(qs, 15)
    page = paginator.get_page(request.GET.get("page"))
    return render(
        request, "notices/notice_list.html",
        {"notices": page, "query": query},
    )


@login_required
def notice_detail(request, pk):
    """Show a single notice."""
    notice = get_object_or_404(Notice, pk=pk)
    return render(request, "notices/notice_detail.html", {"notice": notice})


@login_required
def notice_create(request):
    """Create a notice."""
    if request.method == "POST":
        form = NoticeForm(request.POST, request.FILES)
        if form.is_valid():
            notice = form.save(commit=False)
            notice.posted_by = request.user
            notice.save()
            messages.success(request, "Notice posted.")
            return redirect("notices:notice_list")
    else:
        form = NoticeForm()
    return render(
        request, "notices/notice_form.html", {"form": form, "title": "Post Notice"}
    )


@login_required
def notice_update(request, pk):
    """Update a notice."""
    notice = get_object_or_404(Notice, pk=pk)
    if request.method == "POST":
        form = NoticeForm(request.POST, request.FILES, instance=notice)
        if form.is_valid():
            form.save()
            messages.success(request, "Notice updated.")
            return redirect("notices:notice_list")
    else:
        form = NoticeForm(instance=notice)
    return render(
        request, "notices/notice_form.html", {"form": form, "title": "Edit Notice"}
    )


@login_required
def notice_delete(request, pk):
    """Delete a notice."""
    notice = get_object_or_404(Notice, pk=pk)
    if request.method == "POST":
        notice.delete()
        messages.success(request, "Notice deleted.")
        return redirect("notices:notice_list")
    return render(
        request, "notices/notice_confirm_delete.html", {"notice": notice}
    )


@login_required
def notification_list(request):
    """List the user's notifications."""
    notifications = request.user.notifications.all()
    return render(
        request, "notices/notification_list.html",
        {"notifications": notifications},
    )


@login_required
def notification_mark_read(request, pk):
    """Mark a notification as read."""
    notification = get_object_or_404(
        Notification, pk=pk, recipient=request.user
    )
    notification.is_read = True
    notification.save()
    return redirect("notices:notification_list")
