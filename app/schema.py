from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class Task(BaseModel):
    tool_name: str
    arguments: Dict[str, Any]
    description: str

class Plan(BaseModel):
    tasks: List[Task]

class ExecutionLog(BaseModel):
    task: str
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None

class OrchestratorResponse(BaseModel):
    status: str
    logs: List[ExecutionLog]
    reason: Optional[str] = None