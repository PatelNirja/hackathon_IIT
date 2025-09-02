from fastapi import APIRouter, HTTPException
from typing import Dict, Any

from core.base_agent.agent_registry import list_agents, create_agent


router = APIRouter(prefix="/agents", tags=["agents"])


@router.get("")
async def get_agents() -> Dict[str, str]:
    return list_agents()


@router.post("/{agent_name}")
async def invoke_agent(agent_name: str, inputs: Dict[str, Any]) -> Dict[str, Any]:
    try:
        agent = create_agent(agent_name)
    except KeyError:
        raise HTTPException(status_code=404, detail=f"Unknown agent: {agent_name}")
    return await agent.handle(inputs)


