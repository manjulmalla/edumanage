"""Views for the library app."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import (
    BookCategoryForm, BookForm, BookIssueForm, BookReturnForm,
)
from .models import Book, BookCategory, BookIssue


@login_required
def book_list(request):
    """List books with search."""
    query = request.GET.get("q", "")
    qs = Book.objects.select_related("category").all()
    if query:
        qs = qs.filter(
            Q(title__icontains=query) | Q(author__icontains=query)
            | Q(isbn__icontains=query)
        )
    paginator = Paginator(qs, 15)
    page = paginator.get_page(request.GET.get("page"))
    return render(
        request, "library/book_list.html", {"books": page, "query": query}
    )


@login_required
def book_detail(request, pk):
    """Show a book with issue history."""
    book = get_object_or_404(Book.objects.select_related("category"), pk=pk)
    issues = book.issues.select_related(
        "student__user", "teacher__user"
    ).all()
    return render(
        request, "library/book_detail.html",
        {"book": book, "issues": issues},
    )


@login_required
def book_create(request):
    """Add a book."""
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Book added.")
            return redirect("library:book_list")
    else:
        form = BookForm()
    return render(
        request, "library/book_form.html", {"form": form, "title": "Add Book"}
    )


@login_required
def book_update(request, pk):
    """Update a book."""
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, "Book updated.")
            return redirect("library:book_list")
    else:
        form = BookForm(instance=book)
    return render(
        request, "library/book_form.html", {"form": form, "title": "Edit Book"}
    )


@login_required
def book_delete(request, pk):
    """Delete a book."""
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        book.delete()
        messages.success(request, "Book deleted.")
        return redirect("library:book_list")
    return render(
        request, "library/book_confirm_delete.html", {"book": book}
    )


@login_required
def category_list(request):
    """List book categories."""
    categories = BookCategory.objects.all()
    return render(
        request, "library/category_list.html", {"categories": categories}
    )


@login_required
def category_create(request):
    """Create a book category."""
    if request.method == "POST":
        form = BookCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Category added.")
            return redirect("library:category_list")
    else:
        form = BookCategoryForm()
    return render(
        request, "library/category_form.html", {"form": form}
    )


@login_required
def issue_book(request):
    """Issue a book to a borrower."""
    if request.method == "POST":
        form = BookIssueForm(request.POST)
        if form.is_valid():
            issue = form.save(commit=False)
            if issue.book.available_copies > 0:
                issue.book.available_copies -= 1
                issue.book.save()
                issue.save()
                messages.success(request, "Book issued.")
                return redirect("library:book_list")
            messages.error(request, "No copies available.")
    else:
        form = BookIssueForm()
    return render(request, "library/issue_book.html", {"form": form})


@login_required
def return_book(request, pk):
    """Return a book and apply fine."""
    issue = get_object_or_404(BookIssue, pk=pk)
    if request.method == "POST":
        form = BookReturnForm(request.POST, instance=issue)
        if form.is_valid():
            returned = form.save(commit=False)
            returned.is_returned = True
            returned.book.available_copies = min(
                returned.book.available_copies + 1,
                returned.book.total_copies,
            )
            returned.book.save()
            returned.save()
            messages.success(request, "Book returned.")
            return redirect("library:book_list")
    else:
        form = BookReturnForm(
            instance=issue,
            initial={"fine_amount": issue.calculate_fine()},
        )
    return render(
        request, "library/return_book.html",
        {"form": form, "issue": issue},
    )
