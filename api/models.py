from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Organization(models.Model):
    name=models.CharField(max_length=255)
    email=models.EmailField()
    phone=models.CharField(max_length=50)
    created_at=models.DateTimeField(auto_now_add=True)

class User(AbstractUser):
    organization=models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        null=True
    )
    ROLES_CHOICES=(
        ("admin","Admin"),
        ("manager","Manager"),
        ("meal","MEAL Officer"),
        ("viewer","Viewer")
    )
    role=models.CharField(
        max_length=20,
        choices=ROLES_CHOICES,
        default="viewer"
    )

class Project(models.Model):
    organization=models.ForeignKey(
        Organization,
        on_delete=models.CASCADE
    )
    name=models.CharField(max_length=255)
    description=models.TextField(blank=True)
    start_date=models.DateField(null=True,blank=True)
    end_date=models.DateField(null=True,blank=True)

class Form(models.Model):
    project=models.ForeignKey(
        Project,
        on_delete=models.CASCADE
    )
    name=models.CharField(max_length=255)
    kobo_uid=models.CharField(max_length=255, blank=True)
    created_at=models.DateTimeField(auto_now_add=True)


class Submission(models.Model):
    form=models.ForeignKey(
        Form,
        on_delete=models.CASCADE
    )
    uuid=models.UUIDField()
    submitted_at=models.DateTimeField()
    data=models.JSONField()

class Indicator(models.Model):
    project=models.ForeignKey(
        Project,
        on_delete=models.CASCADE
    )
    name=models.CharField(max_length=255)
    field_name=models.CharField(
        max_length=255
    )
    aggregation=models.CharField(max_length=50)


class Report(models.Model):
    project=models.ForeignKey(
        Project,
        on_delete=models.CASCADE
    )
    title=models.CharField(max_length=255)
    pdf_file=models.FileField(upload_to="reports/")
    created_at=models.DateTimeField(auto_now_add=True)