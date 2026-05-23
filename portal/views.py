from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def departments(request):
    dept_list = ['CSE', 'IT', 'ECE', 'EEE']
    return render(request, 'departments.html', {'depts': dept_list})

def faculty(request):
    faculty_list = [
        {'name': 'Dr. Rao', 'dept': 'CSE'},
        {'name': 'Ms. Priya', 'dept': 'IT'},
    ]
    return render(request, 'faculty.html', {'faculty': faculty_list})