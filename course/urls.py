from django.urls import path

from .views import all_courses, student_list, course_detail, create_like

urlpatterns = [
    path('', all_courses, name='all_courses'),

    path('students/', student_list, name='student_list'),

    path('course/<int:course_id>/', course_detail, name='course_detail'),

    path('add/bookmark/<int:course_id>/', create_like, name='create_like')
]
