from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse

from .models import Student


# 1. Home Page
def Home(request):
    return render(request, 'home/home.html')


# 2. Simple Page
def page(request):
    return HttpResponse("This is my first Django Page")


# 3. Student List with Search and Age Filter
@login_required(login_url='user_login')
def student_list(request):
    query = request.GET.get('search', '')
    age = request.GET.get('age', '')

    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query)
        )

    if age:
        students = students.filter(age=age)

    return render(request, 'home/student.html', {
        'students': students
    })


# 4. Student Details
@login_required(login_url='user_login')
def student_detail(request, id):
    student = get_object_or_404(Student, id=id)

    return render(request, 'home/student_detail.html', {
        'student': student
    })


# 5. Add Student with Validation
@login_required(login_url='user_login')
def add_student(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        age = request.POST.get('age', '').strip()

        if not name or not email or not age:
            messages.error(request, 'All fields are required!')
        else:
            try:
                validate_email(email)

                if not age.isdigit() or int(age) <= 0:
                    messages.error(request, 'Please enter a valid age!')

                elif Student.objects.filter(email=email).exists():
                    messages.error(request, 'Email already exists!')

                else:
                    Student.objects.create(
                        name=name,
                        email=email,
                        age=int(age)
                    )

                    messages.success(request, 'Student Added Successfully!')
                    return redirect('student_list')

            except ValidationError:
                messages.error(request, 'Please enter a valid email!')

    return render(request, 'home/add_student.html')


# 6. Update Student with Validation
@login_required(login_url='user_login')
def update_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        age = request.POST.get('age', '').strip()

        if not name or not email or not age:
            messages.error(request, 'All fields are required!')
        else:
            try:
                validate_email(email)

                if not age.isdigit() or int(age) <= 0:
                    messages.error(request, 'Please enter a valid age!')

                elif Student.objects.filter(email=email).exclude(id=id).exists():
                    messages.error(request, 'Email already exists!')

                else:
                    student.name = name
                    student.email = email
                    student.age = int(age)
                    student.save()

                    messages.success(request, 'Student Updated Successfully!')
                    return redirect('student_list')

            except ValidationError:
                messages.error(request, 'Please enter a valid email!')

    return render(request, 'home/update_student.html', {
        'student': student
    })


# 7. Delete Student
@login_required(login_url='user_login')
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student Deleted Successfully!')
        return redirect('student_list')

    return render(request, 'home/delete_student.html', {
        'student': student
    })


# 8. Register
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Account Created Successfully! Please Login.'
            )
            return redirect('user_login')
    else:
        form = UserCreationForm()

    return render(request, 'home/register.html', {
        'form': form
    })


# 9. Login
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            messages.success(request, 'Login Successful! Welcome.')
            return redirect('dashboard')

        messages.error(request, 'Invalid Username or Password!')
        return redirect('user_login')

    return render(request, 'home/login.html')


# 10. Dashboard
@login_required(login_url='user_login')
def dashboard(request):
    total_students = Student.objects.count()

    return render(request, 'home/dashboard.html', {
        'total_students': total_students
    })


# 11. Logout
def user_logout(request):
    logout(request)
    messages.success(request, 'Logout Successful!')
    return redirect('user_login')