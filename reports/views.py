"""Views for the reports app (PDF generation via ReportLab)."""
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer,
)

from attendance.models import Attendance
from fees.models import Invoice, Payment
from grades.models import Grade
from students.models import Student
from teachers.models import Teacher


@login_required
def report_index(request):
    """Reports landing page."""
    return render(request, "reports/report_index.html")


def _pdf_response(filename):
    """Return an HttpResponse configured for PDF download."""
    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    return response


@login_required
def student_report_pdf(request):
    """Generate a PDF report of all students."""
    response = _pdf_response("student_report.pdf")
    doc = SimpleDocTemplate(
        response, pagesize=A4, topMargin=2 * cm, bottomMargin=2 * cm
    )
    styles = getSampleStyleSheet()
    elements = [
        Paragraph("Student Report", styles["Title"]),
        Spacer(1, 0.5 * cm),
    ]
    students = Student.objects.select_related(
        "user", "department"
    ).order_by("student_id")
    data = [["ID", "Name", "Department", "Roll", "Gender"]]
    for s in students:
        data.append([
            s.student_id, s.full_name, s.department.name if s.department else "-",
            s.roll_number or "-", s.gender or "-",
        ])
    table = Table(data, repeatRows=1)
    table.setStyle(_table_style())
    elements.append(table)
    doc.build(elements)
    return response


@login_required
def teacher_report_pdf(request):
    """Generate a PDF report of all teachers."""
    response = _pdf_response("teacher_report.pdf")
    doc = SimpleDocTemplate(response, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = [Paragraph("Teacher Report", styles["Title"]), Spacer(1, 0.5 * cm)]
    teachers = Teacher.objects.select_related("user", "department")
    data = [["ID", "Name", "Department", "Qualification", "Experience"]]
    for t in teachers:
        data.append([
            t.teacher_id, t.full_name,
            t.department.name if t.department else "-",
            t.qualification or "-", f"{t.experience_years} yrs",
        ])
    table = Table(data, repeatRows=1)
    table.setStyle(_table_style())
    elements.append(table)
    doc.build(elements)
    return response


@login_required
def attendance_report_pdf(request):
    """Generate a PDF attendance report per student."""
    response = _pdf_response("attendance_report.pdf")
    doc = SimpleDocTemplate(response, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = [
        Paragraph("Attendance Report", styles["Title"]), Spacer(1, 0.5 * cm)
    ]
    students = Student.objects.select_related("user")[:100]
    data = [["Student", "Total", "Present", "Percentage"]]
    for s in students:
        total = Attendance.objects.filter(student=s).count()
        present = Attendance.objects.filter(
            student=s, status__in=["present", "late"]
        ).count()
        pct = Attendance.attendance_percentage(s)
        data.append([s.full_name, total, present, f"{pct}%"])
    table = Table(data, repeatRows=1)
    table.setStyle(_table_style())
    elements.append(table)
    doc.build(elements)
    return response


@login_required
def result_report_pdf(request, pk):
    """Generate a result/transcript PDF for one student."""
    student = get_object_or_404(Student, pk=pk)
    response = _pdf_response(f"result_{student.student_id}.pdf")
    doc = SimpleDocTemplate(response, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = [
        Paragraph("Result Report", styles["Title"]),
        Paragraph(student.full_name, styles["Heading2"]),
        Spacer(1, 0.5 * cm),
    ]
    grades = Grade.objects.filter(
        student=student, is_published=True
    ).select_related("course", "exam")
    data = [["Course", "Exam", "Marks", "Grade", "GPA"]]
    for g in grades:
        data.append([
            g.course.code, g.exam.title if g.exam else "-",
            f"{g.marks_obtained}/{g.total_marks}",
            g.grade_letter, g.gpa,
        ])
    table = Table(data, repeatRows=1)
    table.setStyle(_table_style())
    elements.append(table)
    cgpa = Grade.calculate_cgpa(student)
    elements.append(Spacer(1, 0.4 * cm))
    elements.append(Paragraph(f"CGPA: {cgpa}", styles["Heading3"]))
    doc.build(elements)
    return response


@login_required
def fee_report_pdf(request):
    """Generate a PDF fee collection report."""
    response = _pdf_response("fee_report.pdf")
    doc = SimpleDocTemplate(response, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = [
        Paragraph("Fee Collection Report", styles["Title"]),
        Spacer(1, 0.5 * cm),
    ]
    collected = Payment.objects.aggregate(total=Sum("amount"))["total"] or 0
    pending = Invoice.objects.filter(is_paid=False).count()
    total_inv = Invoice.objects.aggregate(total=Sum("amount"))["total"] or 0
    summary = ParagraphStyle("summary", parent=styles["Normal"])
    elements.append(Paragraph(
        f"Total Invoiced: {total_inv}<br/>Collected: {collected}"
        f"<br/>Pending Invoices: {pending}", summary
    ))
    elements.append(Spacer(1, 0.4 * cm))
    payments = Payment.objects.select_related("invoice__student__user")
    data = [["Invoice", "Student", "Amount", "Method", "Date"]]
    for p in payments:
        data.append([
            p.invoice_id,
            p.invoice.student.full_name if p.invoice.student else "-",
            p.amount, p.method, str(p.paid_on),
        ])
    table = Table(data, repeatRows=1)
    table.setStyle(_table_style())
    elements.append(table)
    doc.build(elements)
    return response


@login_required
def library_report_pdf(request):
    """Generate a PDF library report."""
    response = _pdf_response("library_report.pdf")
    doc = SimpleDocTemplate(response, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = [
        Paragraph("Library Report", styles["Title"]), Spacer(1, 0.5 * cm)
    ]
    from library.models import Book

    books = Book.objects.select_related("category")
    data = [["ISBN", "Title", "Author", "Available", "Total"]]
    for b in books:
        data.append([
            b.isbn, b.title, b.author, b.available_copies, b.total_copies,
        ])
    table = Table(data, repeatRows=1)
    table.setStyle(_table_style())
    elements.append(table)
    doc.build(elements)
    return response


def _table_style():
    """Reusable blue/white table style."""
    return TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0d6efd")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cccccc")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#f2f6fc")]),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ])
