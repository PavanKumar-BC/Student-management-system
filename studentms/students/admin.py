from django.contrib import admin
from .models import Student, Mark, Fee,Attendance

admin.site.register(Student)
admin.site.register(Mark)
admin.site.register(Fee)
admin.site.register(Attendance)