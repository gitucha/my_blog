from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def hello_world(request):
    context = {
        'message' : 'Welcome to the home page'
    }
    return render (request, 'index.html', context)

def student_list(request):
    students = [
        {"name": "Alice", "age": 20, "grade": "A"},
        {"name": "Bob", "age": 22, "grade": "B"},
        {"name": "Charlie", "age": 21, "grade": "C"},
    ]
    return render(request, 'students/student_list.html', {'students': students})