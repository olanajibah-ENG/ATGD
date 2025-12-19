from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView
)
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination
import requests
from rest_framework import viewsets, status 
from rest_framework.decorators import action
from rest_framework.response import Response
from core_upm.business_logic import ProjectService
from core_upm.models.project import Project
from core_upm.serializers.project_serializer import ProjectListCreateSerializer
from core_upm.serializers.project_serializer import ProjectRetrieveUpdateDestroySerializer


class ProjectPagination(PageNumberPagination):
    """Pagination class for Project list views."""
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100



class ProjectListCreateAPIView(ListCreateAPIView):
    """
    سرد جميع المشاريع أو إنشاء مشروع جديد.
    """
    permission_classes = [IsAuthenticated]

    
    pagination_class = ProjectPagination

    def get_queryset(self):
        """
        تصفية المشاريع لعرض مشاريع المستخدم الحالي فقط.
        Filter projects to show only the current user's projects.
        """
        service = ProjectService()
        return service.get_user_projects(user=self.request.user)

    def get_serializer_class(self):
        
        from core_upm.serializers.project_serializer import ProjectListCreateSerializer
        return ProjectListCreateSerializer

    def perform_create(self, serializer):
        """
        تجاوز عملية الإنشاء لاستخدام خدمة الأعمال (Business Service).
        """
        service = ProjectService()
        
        service_data = {
            'project_name': serializer.validated_data.get('project_name'),
            'project_description': serializer.validated_data.get('project_description', '')
        }
        project = service.create_new_project(user=self.request.user, data=service_data)
       
        serializer.instance = project



class ProjectRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    """
    استرداد، تحديث، أو حذف مشروع محدد.
    """
  
    permission_classes = [IsAuthenticated]

   
    lookup_field = 'project_id'
    lookup_url_kwarg = 'project_id'

    def get_queryset(self):
        """
        تصفية المشاريع لعرض مشاريع المستخدم الحالي فقط.
        Filter projects to show only the current user's projects.
        """
        service = ProjectService()
        return service.get_user_projects(user=self.request.user) 

    def get_serializer_class(self):
        
        from core_upm.serializers.project_serializer import ProjectRetrieveUpdateDestroySerializer 
        return ProjectRetrieveUpdateDestroySerializer

    def perform_update(self, serializer):
        """
        تجاوز عملية التحديث لاستخدام خدمة الأعمال.
        """
        service = ProjectService()
        project = self.get_object()
       
        service_data = {}
        if 'project_title' in serializer.validated_data:
            service_data['project_title'] = serializer.validated_data['project_title']
        if 'project_description' in serializer.validated_data:
            service_data['project_description'] = serializer.validated_data['project_description']
        updated_project = service.update_project(
            project=project,
            data=service_data,
            user=self.request.user
        )
       
        serializer.instance = updated_project
        
    def perform_destroy(self, instance):
        """
        تجاوز عملية الحذف لاستخدام خدمة الأعمال.
        """
        service = ProjectService()
        project_id = str(instance.project_id)
        service.delete_project(project_id=project_id, user=self.request.user)


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all() 
    def get_serializer_class(self):
        if self.action in ['list', 'create']:
            return ProjectListCreateSerializer
       
        return ProjectRetrieveUpdateDestroySerializer

   

    @action(detail=True, methods=['post'])
    def send_for_analysis(self, request, pk=None):
        project = self.get_object() 
        
        mock_code_content = f"print('Hello from UPM Project {project.title}, ID: {project.id}\\nThis is some mock Python code for analysis.')"
        mock_filename = f"project_{project.id}_main.py"
        mock_file_type = "python"

        ai_service_url = "http://ai_web:8000/api/analysis/codefiles/"

        try:
            response = requests.post(
                ai_service_url,
                json={
                    "filename": mock_filename,
                    "file_type": mock_file_type,
                    "content": mock_code_content,
                    "source_project_id": str(project.id) 
                }
            )
            response.raise_for_status() 
            ai_response_data = response.json()
            


            return Response(
                {"message": "Code sent for analysis", "ai_response": ai_response_data},
                status=status.HTTP_202_ACCEPTED
            )
        except requests.exceptions.RequestException as e:
            return Response(
                {"error": f"Failed to send code for analysis: {e}. AI Service might be down or misconfigured."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

