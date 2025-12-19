# Ai_project/core_ai/models.py
from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field
from bson import ObjectId
from pydantic.json import ENCODERS_BY_TYPE

class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, value,values,config,field): # عودة إلى توقيع أبسط، حيث أن info لم تعد ضرورية هنا
        if not ObjectId.is_valid(value):
            raise ValueError("Invalid ObjectId")
        return ObjectId(value)
        
    @classmethod
    def modify_schema(cls, field_schema):
        field_schema.update(type="string")

ENCODERS_BY_TYPE[PyObjectId]=str

# الآن قم بتحديث كل نماذج BaseModel لتغيير `allow_population_by_field_name`
class CodeFile(BaseModel):
    id: Optional[PyObjectId] = Field(default=None,alias="_id")
    filename: str
    file_type: str  # e.g., 'python', 'java', 'javascript'
    content: str
    uploaded_at: datetime = Field(default_factory=datetime.utcnow)
    source_project_id: Optional[str] = None  # لربطها بمشروع UPM
    analysis_status: str = "PENDING"  # PENDING, IN_PROGRESS, COMPLETED, FAILED

    class Config:
        allow_population_by_field_name = True # تم تغيير هذا
        validate_by_name = True # استخدم هذا بدلاً منه
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}


class AnalysisResult(BaseModel):
    id: Optional[PyObjectId] = Field(default=None,alias="_id")
    code_file_id: PyObjectId # ربط بنموذج CodeFile
    analysis_started_at: datetime = Field(default_factory=datetime.utcnow)
    analysis_completed_at: Optional[datetime] = None
    status: str = "IN_PROGRESS" # IN_PROGRESS, COMPLETED, FAILED
    ast_structure: Optional[Dict[str, Any]] = None
    extracted_features: Optional[Dict[str, Any]] = None
    dependencies: Optional[List[str]] = None
    dependency_graph: Optional[Dict[str, Any]] = None
    semantic_analysis_data: Optional[Dict[str, Any]] = None
    class_diagram_data: Optional[Dict[str, Any]] = None

    class Config:
        allow_population_by_field_name = True # تم تغيير هذا
        validate_by_name = True # استخدم هذا بدلاً منه
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}


class AnalysisJob(BaseModel):
    id: Optional[PyObjectId] = Field(default=None,alias="_id")
    code_file_id: PyObjectId # ربط بنموذج CodeFile
    status: str = "CREATED"  # CREATED, STARTED, COMPLETED, FAILED
    created_at: datetime = Field(default_factory=datetime.utcnow)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    error_message: Optional[str] = None

    class Config:
        allow_population_by_field_name = True # تم تغيير هذا
        validate_by_name = True # استخدم هذا بدلاً منه
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}
