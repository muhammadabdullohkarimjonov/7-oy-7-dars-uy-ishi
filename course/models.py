from django.db import models
from django.contrib.auth.models import User
from django.contrib import admin
from django.utils.safestring import mark_safe


class Course(models.Model):
    title = models.CharField(max_length=255, verbose_name='Nomi')
    description = models.TextField(max_length=500, verbose_name='Malumot')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Narxi' )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Kurs'
        verbose_name_plural = 'Kurslar'
        ordering = ['-id']

    @admin.display(description="Rasmi")
    def get_image(self, course):
        if course.poster:
            return mark_safe(f'<img src="{course.poster.url}" width="150px">')
        else:
            return '-'


class Student(models.Model):
    full_name = models.CharField(max_length=200, verbose_name='F.I.SH')
    birth_year = models.IntegerField(verbose_name='Tug`ilgan yil')
    phone_number = models.CharField(max_length=20, verbose_name='Telefon raqam')
    courses = models.ManyToManyField(Course, related_name='students')

    def __str__(self):
        return self.full_name

class CourseLike(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

class Comment(models.Model):
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.text


