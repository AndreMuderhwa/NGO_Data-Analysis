from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Organization, User, Project, Form, Submission, Indicator, Report
from .serializers import (
    OrganizationSerializer,
    UserSerializer,
    ProjectSerializer,
    FormSerializer,
    SubmissionSerializer,
    IndicatorSerializer,
    ReportSerializer
)


class OrganizationViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour les opérations CRUD sur Organization
    """
    queryset = Organization.objects.all()
    serializer_class = OrganizationSerializer
    #permission_classes = [IsAuthenticated]


class UserViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour les opérations CRUD sur User
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    #permission_classes = [IsAuthenticated]


class ProjectViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour les opérations CRUD sur Project
    """
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    #permission_classes = [IsAuthenticated]


class FormViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour les opérations CRUD sur Form
    """
    queryset = Form.objects.all()
    serializer_class = FormSerializer
    #permission_classes = [IsAuthenticated]


class SubmissionViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour les opérations CRUD sur Submission
    """
    queryset = Submission.objects.all()
    serializer_class = SubmissionSerializer
    #permission_classes = [IsAuthenticated]


class IndicatorViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour les opérations CRUD sur Indicator
    """
    queryset = Indicator.objects.all()
    serializer_class = IndicatorSerializer
    #permission_classes = [IsAuthenticated]


class ReportViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour les opérations CRUD sur Report
    """
    queryset = Report.objects.all()
    serializer_class = ReportSerializer
    #permission_classes = [IsAuthenticated]

