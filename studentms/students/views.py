from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Student, Mark, Attendance, Fee
from .forms import StudentLoginForm, ContactAdminForm, StudentForm
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from io import BytesIO

# Login view
def student_login(request):
    if request.method == 'POST':
        form = StudentLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            try:
                student = Student.objects.get(username=username, password=password)
                request.session['student_id'] = student.id
                return redirect('student_dashboard')
            except Student.DoesNotExist:
                messages.error(request, 'Invalid credentials')
    else:
        form = StudentLoginForm()
    return render(request, 'students/student_login.html', {'form': form})

# Dashboard
def student_dashboard(request):
    student_id = request.session.get('student_id')
    if not student_id:
        return redirect('student_login')

    student = Student.objects.get(id=student_id)
    marks = Mark.objects.filter(student=student)
    attendance = Attendance.objects.filter(student=student)
    fees = Fee.objects.filter(student=student)

    return render(request, 'students/student_dashboard.html', {
        'student': student,
        'marks': marks,
        'attendance': attendance,
        'fees': fees
    })

# Contact admin
def contact_admin(request):
    student_id = request.session.get('student_id')
    if not student_id:
        return redirect('student_login')

    if request.method == 'POST':
        form = ContactAdminForm(request.POST)
        if form.is_valid():
            messages.success(request, 'Message sent to admin!')
            return redirect('student_dashboard')
    else:
        form = ContactAdminForm()
    return render(request, 'students/contact_admin.html', {'form': form})

# Download report card
def download_report_card(request):
    student_id = request.session.get('student_id')
    if not student_id:
        return redirect('student_login')

    student = Student.objects.get(id=student_id)
    marks = Mark.objects.filter(student=student)

    buffer = BytesIO()
    p = canvas.Canvas(buffer)
    p.setFont("Helvetica-Bold", 16)
    p.drawString(200, 800, f"Report Card: {student.name}")

    y = 750
    for mark in marks:
        p.drawString(100, y, f"{mark.subject}: {mark.marks}")
        y -= 25

    p.showPage()
    p.save()
    buffer.seek(0)
    return HttpResponse(buffer, content_type='application/pdf')

# Logout
def student_logout(request):
    request.session.flush()
    return redirect('student_login')
