from django.shortcuts import render, get_object_or_404, redirect
from sqlalchemy.sql.functions import user

from .models import Course, Student, CourseLike
from django.contrib.auth.decorators import login_required

from django.shortcuts import render
from .models import Course, Student


def course_detail(request, course_id):
    course = Course.objects.get(id=course_id)

    context = {
        'course': course,
        'students': course.students.all()
    }

    return render(request, 'course/course_detail.html', context)

def all_courses(request):
    courses = Course.objects.all()
    if request.user.is_authenticated:
        for course in courses:
            if CourseLike.objects.filter(course=course, user=request.user).exists():
                course.like = True
            else:
                course.like = False
            course.save()
    context = {
        'courses': courses
    }
    return render(request, 'course/all_course_list.html', context)

def student_list(request):
    students = Student.objects.all()
    context = {
        'students': students
    }
    return render(request, 'course/students_list.html', context)

@login_required(login_url='all_courses')
def create_like(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    like, created = CourseLike.objects.get_or_create(course=course, user=request.user)
    if not created:
        like.delete()
    return redirect('all_courses')

