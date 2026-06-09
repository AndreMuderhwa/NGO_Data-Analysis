from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    OrganizationViewSet,
    UserViewSet,
    ProjectViewSet,
    FormViewSet,
    SubmissionViewSet,
    IndicatorViewSet,
    ReportViewSet
)

# Créer le routeur et enregistrer les ViewSets
router = DefaultRouter()
router.register(r'organizations', OrganizationViewSet)
router.register(r'users', UserViewSet)
router.register(r'projects', ProjectViewSet)
router.register(r'forms', FormViewSet)
router.register(r'submissions', SubmissionViewSet)
router.register(r'indicators', IndicatorViewSet)
router.register(r'reports', ReportViewSet)

# Les URLs seront générées automatiquement par le routeur
urlpatterns = [
    path('', include(router.urls)),
]
