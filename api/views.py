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


class DynamicIncludeViewSetMixin:
    """
    Mixin pour supporter les relations imbriquées via le querystring.
    Utilisation: GET /api/projects/1/?include=organization,forms
    """
    def get_serializer_context(self):
        context = super().get_serializer_context()
        # Récupérer les paramètres include du querystring
        include_param = self.request.query_params.get('include', '')
        include_list = [x.strip() for x in include_param.split(',') if x.strip()]
        context['include'] = include_list
        return context


class OrganizationViewSet(DynamicIncludeViewSetMixin, viewsets.ModelViewSet):
    """
    ViewSet pour les opérations CRUD sur Organization.
    GET /api/organizations/ - Lister tous
    GET /api/organizations/1/ - Récupérer un
    POST /api/organizations/ - Créer
    PUT /api/organizations/1/ - Modifier
    DELETE /api/organizations/1/ - Supprimer
    """
    queryset = Organization.objects.all()
    serializer_class = OrganizationSerializer
    #permission_classes = [IsAuthenticated]


class UserViewSet(DynamicIncludeViewSetMixin, viewsets.ModelViewSet):
    """
    ViewSet pour les opérations CRUD sur User.
    QueryString: ?include=organization
    """
    queryset = User.objects.all().select_related('organization')
    serializer_class = UserSerializer
    #permission_classes = [IsAuthenticated]


class ProjectViewSet(DynamicIncludeViewSetMixin, viewsets.ModelViewSet):
    """
    ViewSet pour les opérations CRUD sur Project.
    QueryString: ?include=organization,forms,indicators,reports
    """
    queryset = Project.objects.all().select_related('organization').prefetch_related('form_set', 'indicator_set', 'report_set')
    serializer_class = ProjectSerializer
    #permission_classes = [IsAuthenticated]


class FormViewSet(DynamicIncludeViewSetMixin, viewsets.ModelViewSet):
    """
    ViewSet pour les opérations CRUD sur Form.
    QueryString: ?include=project,submissions
    """
    queryset = Form.objects.all().select_related('project').prefetch_related('submission_set')
    serializer_class = FormSerializer
    #permission_classes = [IsAuthenticated]


class SubmissionViewSet(DynamicIncludeViewSetMixin, viewsets.ModelViewSet):
    """
    ViewSet pour les opérations CRUD sur Submission.
    QueryString: ?include=form
    """
    queryset = Submission.objects.all().select_related('form')
    serializer_class = SubmissionSerializer
    #permission_classes = [IsAuthenticated]


class IndicatorViewSet(DynamicIncludeViewSetMixin, viewsets.ModelViewSet):
    """
    ViewSet pour les opérations CRUD sur Indicator.
    QueryString: ?include=project
    """
    queryset = Indicator.objects.all().select_related('project')
    serializer_class = IndicatorSerializer
    #permission_classes = [IsAuthenticated]


class ReportViewSet(DynamicIncludeViewSetMixin, viewsets.ModelViewSet):
    """
    ViewSet pour les opérations CRUD sur Report.
    QueryString: ?include=project
    """
    queryset = Report.objects.all().select_related('project')
    serializer_class = ReportSerializer
    #permission_classes = [IsAuthenticated]