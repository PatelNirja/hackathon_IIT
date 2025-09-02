"""
Orchestrator API Routes
Handles all orchestrator-related endpoints for the FarmXpert system
"""

from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from typing import Optional, Dict, Any
import uuid
from datetime import datetime

from core.orchestrator.farm_orchestrator import FarmOrchestrator
from core.orchestrator.session_manager import SessionManager
from core.orchestrator.intent_engine import IntentEngine
from core.orchestrator.workflow_engine import WorkflowEngine
from core.base_agent.agent_registry import AgentRegistry
from interfaces.api.schemas.request_schemas import OrchestrateRequest
from interfaces.api.schemas.response_schemas import OrchestrateResponse

router = APIRouter(prefix="/orchestrator", tags=["orchestrator"])

# Initialize orchestrator components with a shared SessionManager
session_manager = SessionManager()
orchestrator = FarmOrchestrator(session_manager=session_manager)
intent_engine = IntentEngine()
workflow_engine = WorkflowEngine()
agent_registry = AgentRegistry()

@router.get("/status")
async def get_system_status():
    """Get system status and available agents"""
    try:
        return {
            "status": "operational",
            "timestamp": datetime.now().isoformat(),
            "available_agents": list(agent_registry.list_agents().keys()),
            "active_sessions": 0,  # TODO: Implement active sessions tracking
            "version": "1.0.0"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get system status: {str(e)}")

@router.post("/process")
async def process_query(request: OrchestrateRequest):
    """Process a farmer query through the orchestrator"""
    if not request.query or not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    
    try:
        # Create session if not provided
        session_id = request.session_id
        if not session_id:
            session_id = await session_manager.create_session()
        
        # Get session to verify it exists
        session = await session_manager.get_session(session_id)
        if not session:
            # Create new session if the provided one doesn't exist
            session_id = await session_manager.create_session()
            session = await session_manager.get_session(session_id)

        # Process the query with timeout
        result = await orchestrator.orchestrate(request.query, session_id, request.context)
        
        # Validate result
        if not result:
            raise HTTPException(status_code=500, detail="Orchestrator returned empty result")
        
        if not result.get("success", False):
            error_msg = result.get("error", "Unknown error occurred")
            # Return graceful response instead of 500 so UI can show the message
            return {
                "response": f"Sorry, I couldn't complete that request. {error_msg}",
                "workflow_id": result.get("workflow_id"),
                "session": {
                    "id": session.session_id if session else session_id,
                    "created_at": session.created_at.isoformat() if session else datetime.now().isoformat(),
                    "last_activity": session.last_activity.isoformat() if session else datetime.now().isoformat()
                },
                "intent": result.get("intent", {}),
                "execution_time": result.get("execution_time", 0),
                "success": False,
                "recommendations": result.get("recommendations", []),
                "warnings": result.get("warnings", []),
                "agent_details": result.get("agent_details", {})
            }
        
        return {
            "response": result.get("response", "No response generated"),
            "workflow_id": result.get("workflow_id"),
            "session": {
                "id": session.session_id if session else session_id,
                "created_at": session.created_at.isoformat() if session else datetime.now().isoformat(),
                "last_activity": session.last_activity.isoformat() if session else datetime.now().isoformat()
            },
            "intent": result.get("intent", {}),
            "execution_time": result.get("execution_time", 0),
            "success": result.get("success", False),
            "recommendations": result.get("recommendations", []),
            "warnings": result.get("warnings", []),
            "agent_details": result.get("agent_details", {})
        }
    except HTTPException:
        # Convert into graceful response so UI does not break
        import logging
        logging.exception("HTTPException in process_query")
        return {
            "response": "Sorry, I couldn't complete that request due to a server error.",
            "success": False
        }
    except Exception as e:
        # Log the error for debugging, but return a structured JSON instead of 500
        import logging
        logging.error(f"Unexpected error in process_query: {str(e)}", exc_info=True)
        return {
            "response": f"Sorry, something went wrong: {str(e)}",
            "success": False
        }

@router.get("/workflow/{workflow_id}/status")
async def get_workflow_status(workflow_id: str):
    """Get the status of a specific workflow"""
    try:
        workflow = workflow_engine.get_workflow(workflow_id)
        if not workflow:
            raise HTTPException(status_code=404, detail="Workflow not found")
        
        return {
            "workflow_id": workflow_id,
            "status": workflow.status.value,
            "progress": workflow.get_progress(),
            "agents": {
                task.agent_name: {
                    "status": task.status.value,
                    "execution_time": task.execution_time,
                    "error_message": task.error_message
                }
                for task in workflow.tasks
            },
            "created_at": workflow.created_at.isoformat(),
            "updated_at": workflow.updated_at.isoformat()
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get workflow status: {str(e)}")

@router.get("/workflow/{workflow_id}/agent/{agent_name}/status")
async def get_agent_status(workflow_id: str, agent_name: str):
    """Get the status of a specific agent in a workflow"""
    try:
        workflow = workflow_engine.get_workflow(workflow_id)
        if not workflow:
            raise HTTPException(status_code=404, detail="Workflow not found")
        
        task = next((t for t in workflow.tasks if t.agent_name == agent_name), None)
        if not task:
            raise HTTPException(status_code=404, detail="Agent not found in workflow")
        
        return {
            "workflow_id": workflow_id,
            "agent_name": agent_name,
            "status": task.status.value,
            "execution_time": task.execution_time,
            "error_message": task.error_message,
            "start_time": task.start_time.isoformat() if task.start_time else None,
            "end_time": task.end_time.isoformat() if task.end_time else None
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get agent status: {str(e)}")

@router.get("/workflow/{workflow_id}/reasoning")
async def get_reasoning_tree(workflow_id: str):
    """Get the reasoning tree for a workflow"""
    try:
        workflow = workflow_engine.get_workflow(workflow_id)
        if not workflow:
            raise HTTPException(status_code=404, detail="Workflow not found")
        
        reasoning_tree = []
        for task in workflow.tasks:
            if task.status.value == "completed" and task.outputs:
                reasoning_tree.append({
                    "id": task.id,
                    "name": task.agent_name,
                    "status": task.status.value,
                    "reasoning": task.outputs.get("reasoning", "Analysis completed"),
                    "recommendations": task.outputs.get("recommendations", []),
                    "warnings": task.outputs.get("warnings", []),
                    "insights": task.outputs.get("insights", []),
                    "execution_time": task.execution_time or 0
                })
        
        return {
            "workflow_id": workflow_id,
            "reasoning_tree": reasoning_tree
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get reasoning tree: {str(e)}")

@router.get("/session/{session_id}")
async def get_session(session_id: str):
    """Get session data"""
    try:
        session = await session_manager.get_session(session_id)
        if not session:
            raise HTTPException(status_code=404, detail="Session not found")
        
        return {
            "session_id": session.session_id,
            "user_id": session.user_id,
            "farm_location": session.farm_location,
            "farm_size": session.farm_size,
            "farm_size_unit": session.farm_size_unit,
            "preferred_language": session.preferred_language,
            "created_at": session.created_at.isoformat(),
            "last_activity": session.last_activity.isoformat(),
            "conversation_history": session.conversation_history,
            "preferences": session.preferences,
            "farm_data": session.farm_data,
            "active_workflows": session.active_workflows
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get session: {str(e)}")

@router.put("/session/{session_id}")
async def update_session(session_id: str, preferences: Dict[str, Any]):
    """Update session preferences"""
    try:
        session = await session_manager.get_session(session_id)
        if not session:
            raise HTTPException(status_code=404, detail="Session not found")
        
        # Update preferences through the manager API
        await session_manager.update_preferences(session_id, preferences)
        session = await session_manager.get_session(session_id)
        
        return {
            "session_id": session.session_id,
            "updated_preferences": preferences,
            "last_activity": session.last_activity.isoformat()
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to update session: {str(e)}")

@router.get("/session/{session_id}/workflows")
async def get_workflow_history(session_id: str):
    """Get workflow history for a session"""
    try:
        session = await session_manager.get_session(session_id)
        if not session:
            raise HTTPException(status_code=404, detail="Session not found")
        
        # Get workflows associated with this session
        workflows = workflow_engine.get_workflows_by_session(session_id)
        
        return {
            "session_id": session_id,
            "workflows": [
                {
                    "workflow_id": w.workflow_id,
                    "status": w.status.value,
                    "created_at": w.created_at.isoformat(),
                    "completed_at": w.completed_at.isoformat() if w.completed_at else None,
                    "agent_count": len(w.tasks)
                }
                for w in workflows
            ]
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get workflow history: {str(e)}")

@router.post("/workflow/{workflow_id}/cancel")
async def cancel_workflow(workflow_id: str):
    """Cancel an ongoing workflow"""
    try:
        workflow = workflow_engine.get_workflow(workflow_id)
        if not workflow:
            raise HTTPException(status_code=404, detail="Workflow not found")
        
        if workflow.status.value == "completed":
            raise HTTPException(status_code=400, detail="Cannot cancel completed workflow")
        
        workflow_engine.cancel_workflow(workflow_id)
        
        return {
            "workflow_id": workflow_id,
            "status": "cancelled",
            "cancelled_at": datetime.now().isoformat()
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to cancel workflow: {str(e)}")

@router.post("/voice/process")
async def process_voice_input(
    audio: UploadFile = File(...),
    session_id: Optional[str] = Form(None)
):
    """Process voice input and convert to text"""
    try:
        # For now, return a mock response
        # In a real implementation, this would use speech-to-text service
        return {
            "query": "What crops should I plant this season?",
            "confidence": 0.95,
            "language": "en",
            "session_id": session_id
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process voice input: {str(e)}")

@router.post("/voice/synthesize")
async def synthesize_voice(text: str, language: str = "en"):
    """Convert text to speech"""
    try:
        # For now, return a mock response
        # In a real implementation, this would use text-to-speech service
        return {
            "audio_url": f"/api/voice/audio/{uuid.uuid4()}.mp3",
            "text": text,
            "language": language,
            "duration": len(text) * 0.1  # Rough estimate
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to synthesize voice: {str(e)}")

@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "components": {
            "orchestrator": "operational",
            "session_manager": "operational",
            "intent_engine": "operational",
            "workflow_engine": "operational"
        }
    }

# Legacy endpoint for backward compatibility
@router.post("", response_model=OrchestrateResponse)
async def orchestrate(payload: OrchestrateRequest) -> OrchestrateResponse:
    result = await orchestrator.orchestrate(query=payload.query, context=payload.context)
    return OrchestrateResponse(**result)


