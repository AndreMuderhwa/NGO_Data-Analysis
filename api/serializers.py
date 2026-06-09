from rest_framework import serializers
from .models import Organization, User, Project, Form, Submission, Indicator, Report


class DynamicSerializerMixin(serializers.Serializer):
    """
    Mixin pour supporter les relations imbriquées optionnelles.
    Permet d'inclure les données des relations via le querystring.
    Utilisation: ?include=organization,forms
    """
    nested_serializers = {}

    def to_representation(self, instance):
        data = super().to_representation(instance)
        include_list = self.context.get('include', [])

        for field_name, serializer_class in self.nested_serializers.items():
            if field_name not in data or not hasattr(instance, field_name):
                continue

            obj = getattr(instance, field_name)
            if obj is None:
                data[field_name] = None
            elif field_name in include_list:
                data[field_name] = serializer_class(obj, context=self.context).data
            elif hasattr(obj, 'id'):
                data[field_name] = obj.id
        
        return data


class OrganizationSerializer(serializers.ModelSerializer, DynamicSerializerMixin):
    class Meta:
        model = Organization
        fields = ['id', 'name', 'email', 'phone', 'created_at']
        read_only_fields = ['id', 'created_at']


class UserSerializer(serializers.ModelSerializer, DynamicSerializerMixin):
    organization = serializers.PrimaryKeyRelatedField(
        queryset=Organization.objects.all(),
        allow_null=True,
        required=False
    )
    nested_serializers = {
        'organization': OrganizationSerializer,
    }

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'organization', 'role']
        read_only_fields = ['id']
    
    def create(self, validated_data):
        validated_data['is_staff']=True
        return super().create(validated_data)


class ProjectSerializer(serializers.ModelSerializer, DynamicSerializerMixin):
    organization = serializers.PrimaryKeyRelatedField(queryset=Organization.objects.all())
    forms = serializers.SerializerMethodField()
    indicators = serializers.SerializerMethodField()
    reports = serializers.SerializerMethodField()
    nested_serializers = {
        'organization': OrganizationSerializer,
    }
    
    class Meta:
        model = Project
        fields = ['id','organization', 'name', 'description', 'start_date', 'end_date', 'forms', 'indicators', 'reports']
        read_only_fields = ['id']
    
    def get_forms(self, obj):
        include_list = self.context.get('include', [])
        if 'forms' in include_list:
            return FormSerializer(obj.form_set.all(), many=True, context={'include': include_list}).data
        return None
    
    def get_indicators(self, obj):
        include_list = self.context.get('include', [])
        if 'indicators' in include_list:
            return IndicatorSerializer(obj.indicator_set.all(), many=True, context={'include': include_list}).data
        return None
    
    def get_reports(self, obj):
        include_list = self.context.get('include', [])
        if 'reports' in include_list:
            return ReportSerializer(obj.report_set.all(), many=True, context={'include': include_list}).data
        return None


class FormSerializer(serializers.ModelSerializer, DynamicSerializerMixin):
    project = serializers.PrimaryKeyRelatedField(queryset=Project.objects.all())
    submissions = serializers.SerializerMethodField()
    nested_serializers = {
        'project': ProjectSerializer,
    }
    
    class Meta:
        model = Form
        fields = ['id', 'project', 'name', 'kobo_uid', 'created_at', 'submissions']
        read_only_fields = ['id', 'created_at']
    
    def get_submissions(self, obj):
        include_list = self.context.get('include', [])
        if 'submissions' in include_list:
            return SubmissionSerializer(obj.submission_set.all(), many=True, context={'include': include_list}).data
        return None


class SubmissionSerializer(serializers.ModelSerializer, DynamicSerializerMixin):
    form = serializers.PrimaryKeyRelatedField(queryset=Form.objects.all())
    nested_serializers = {
        'form': FormSerializer,
    }
    
    class Meta:
        model = Submission
        fields = ['id', 'form', 'uuid', 'submitted_at', 'data']
        read_only_fields = ['id']


class IndicatorSerializer(serializers.ModelSerializer, DynamicSerializerMixin):
    project = serializers.PrimaryKeyRelatedField(queryset=Project.objects.all())
    nested_serializers = {
        'project': ProjectSerializer,
    }
    
    class Meta:
        model = Indicator
        fields = ['id', 'project', 'name', 'field_name', 'aggregation']
        read_only_fields = ['id']


class ReportSerializer(serializers.ModelSerializer, DynamicSerializerMixin):
    project = serializers.PrimaryKeyRelatedField(queryset=Project.objects.all())
    nested_serializers = {
        'project': ProjectSerializer,
    }
    
    class Meta:
        model = Report
        fields = ['id', 'project', 'title', 'pdf_file', 'created_at']
        read_only_fields = ['id', 'created_at']
