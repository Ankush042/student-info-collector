
from django.shortcuts import render, redirect

STUDENTS = []


def home(request):
    return render(request, 'students/home.html')


def add_student(request):
    error = ''

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        age = request.POST.get('age', '').strip()
        course = request.POST.get('course', '').strip()
        city = request.POST.get('city', '').strip()

        if name and email and age and course and city:
            try:
                age = int(age)

                if age < 16:
                    error = 'Age must be at least 16.'
                else:
                    student = {
                        'name': name,
                        'email': email,
                        'age': age,
                        'course': course,
                        'city': city
                    }

                    STUDENTS.append(student)
                    return redirect('student_list')

            except ValueError:
                error = 'Please enter a valid age.'

        else:
            error = 'Please fill in all fields.'

    return render(request, 'students/add_student.html', {
        'error': error
    })


def student_list(request):
    return render(request, 'students/student_list.html', {
        'students': STUDENTS,
        'total': len(STUDENTS)
    })
