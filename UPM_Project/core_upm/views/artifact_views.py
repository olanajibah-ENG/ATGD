# core_upm/views/artifact_views.py

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.core.exceptions import PermissionDenied, ValidationError
from core_upm.business_logic import artifact_service_instance 
from core_upm.business_logic import artifact_service_instance
from core_upm.serializers import CodeArtifactSerializer, CodeArtifactDetailSerializer
from core_upm.models.artifact import CodeArtifact 

class ArtifactRetrieveUpdateDestroyAPIView(APIView):
    """View لجلب، تحديث، وحذف مادة برمجية فردية."""
    permission_classes = [IsAuthenticated]

    def __init__(self, **kwargs):
       super().__init__(**kwargs)
       self.artifact_service = artifact_service_instance

    def get(self, request, code_id):
       
        try:
            artifact = self.artifact_service.retrieve_artifact_with_content(code_id, request.user)
            serializer = CodeArtifactDetailSerializer(artifact) 
            return Response(serializer.data)
        except PermissionDenied as e:
            return Response({"detail": str(e)}, status=status.HTTP_403_FORBIDDEN)
        except CodeArtifact.DoesNotExist: 
            return Response({"detail": "Artifact not found."}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code_id):
        
        try:
            
            artifact = self.artifact_service.get_artifact_by_id_if_authorized(code_id, request.user)
            
            
            serializer = CodeArtifactSerializer(artifact, data=request.data, partial=True) 
            
            if serializer.is_valid():
                updated_artifact = self.artifact_service.update_artifact_metadata(artifact, serializer.validated_data) 
                return Response(CodeArtifactSerializer(updated_artifact).data)
                
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except PermissionDenied as e:
            return Response({"detail": str(e)}, status=status.HTTP_403_FORBIDDEN)
        except ValidationError as e:
            return Response({"detail": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except CodeArtifact.DoesNotExist:
            return Response({"detail": "Artifact not found."}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code_id):
        
        try:

            self.artifact_service.delete_artifact(code_id, request.user)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except PermissionDenied as e:
            return Response({"detail": str(e)}, status=status.HTTP_403_FORBIDDEN)
        except CodeArtifact.DoesNotExist:
            return Response({"detail": "Artifact not found."}, status=status.HTTP_404_NOT_FOUND)

class ArtifactListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.artifact_service = artifact_service_instance

    def get(self, request, project_id):
        
        try:
            artifacts = self.artifact_service.get_project_artifacts(project_id, request.user)
            serializer = CodeArtifactSerializer(artifacts, many=True)
            return Response(serializer.data)
        except PermissionDenied as e:
            return Response({"detail": str(e)}, status=status.HTTP_403_FORBIDDEN)
        except ValidationError as e:
            return Response({"detail": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    
    def post(self, request, project_id):
        
        data = request.data.copy()
        code_content = data.pop('code_content', None) 
    
        serializer = CodeArtifactSerializer(data=data)

       
        is_metadata_valid = serializer.is_valid()

       
        has_code_content = code_content is not None and code_content.strip()
        has_uploaded_file = 'uploaded_file' in request.data and request.data['uploaded_file']
        is_content_provided = has_code_content or has_uploaded_file
 
        if is_metadata_valid and is_content_provided:
            try:
                validated_data = serializer.validated_data

                
                if has_uploaded_file:
                    uploaded_file = request.data['uploaded_file']
                    try:
                        file_content = uploaded_file.read().decode('utf-8')
                        validated_data['code_content'] = file_content
                    except Exception as e:
                        return Response({"error": f"Failed to read uploaded file: {str(e)}"}, status=status.HTTP_400_BAD_REQUEST)
                else:
                    
                    validated_data['code_content'] = code_content 
                
                
                artifact = self.artifact_service.create_artifact_in_project(
                    project_id,
                    request.user,
                    validated_data
                )
                return Response(CodeArtifactSerializer(artifact).data, status=status.HTTP_201_CREATED)
            
            except PermissionDenied as e:
                return Response({"detail": str(e)}, status=status.HTTP_403_FORBIDDEN)
            
           
            except ValidationError as e:
                
                return Response({"detail": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
        
        if not is_content_provided:
    
            if not is_metadata_valid:
               
                serializer.errors['code_content'] = ["Either 'code_content' (raw text) or 'uploaded_file' must be provided."]
            else:
               
                return Response({'code_content': ["Either 'code_content' (raw text) or 'uploaded_file' must be provided."]}, status=status.HTTP_400_BAD_REQUEST)

       
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)