from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'age')
    search_fields = ('name', 'email')
    list_filter = ('age',)
    ordering = ('name',)
    list_per_page = 10


admin.site.site_header = "Student Management Administration"
admin.site.site_title = "Student Management Admin"
admin.site.index_title = "Welcome to Student Management Dashboard"