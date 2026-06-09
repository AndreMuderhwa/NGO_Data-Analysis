from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
# Register your models here.

from . models import User

class CustomUserAdmin(UserAdmin):
    model=User
    list_display=[
        "email",
        "first_name",
        "last_name",
        "role"
    ]
    search_fields=[
        "email",
        "role",
        "first_name"
    ]
admin.site.register(User,CustomUserAdmin)