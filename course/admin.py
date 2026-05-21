from django.contrib import admin
from . models import Course, Student, Comment
from django.utils.safestring import mark_safe

admin.site.site_header = "Fn40"
admin.site.site_title = "fn40"
admin.site.login_template = "admin/my_login.html"
admin.site.logout_template = "admin/logout.html"

class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    readonly_fields = ('user',)

    class CommentInline(admin.TabularInline):
        model = Comment
        extra = 0
        readonly_fields = ("user",)

        def get_formset(self, request, obj=None, **kwargs):
            formset = super().get_formset(request, obj, **kwargs)

            original_save_new = formset.save_new

            def save_new(form, commit=True):
                instance = original_save_new(form, commit=False)
                instance.user = request.user

                if commit:
                    instance.save()

                return instance

            formset.save_new = save_new
            return formset

class CourseAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'birth_year', 'get_image', 'my_test_func','time_check','phone_number')
    list_display_links = ('full_name',)
    list_filter = ('birth_year',)
    list_editable = ('birth_year',)
    search_fields = ('full_name', 'birth_year','phone_number')
    fields = (
        ('full_name', 'phone_number'),
        ('',),
        ('birth_year',)
    )
    fieldsets = [
        (
            "Asosiy",
            {
                'fields': ['full_name'],
            }
        ),
        # (
        #    "Media",
        #    {
        #        'fields': [''],
        #        'classes': ['collapse'],
        #        'description': 'Bu yerda rasm va video bo`ladi'
        #    }
        # ),
        (
            "Tug'ilgan kun",
            {
                'fields': ['birth_year'],
                'classes': ['collapse'],

            }
        ),
        (
            "Telefon nomer",
            {
                'fields': ['phone_number'],
                'classes': ['collapse']
            }
        )
    ]
    inlines = [
        CommentInline
    ]

    @admin.display(description="Rasmi")
    def get_image(self, course):
        if course.poster:
            return mark_safe(f'<img src="{course.poster.url}" width="150px">')
        else:
            return '-'

    @admin.display(boolean=True)
    def my_test_func(self, obj):
        if obj.birth_year > 1990:
            return False
        return True

    @admin.display(description="Vaqt bo`ldi")
    def time_check(self, obj):
        return 2026 - obj.birth_year

admin.site.register(Course, CourseAdmin)
admin.site.register(Student)