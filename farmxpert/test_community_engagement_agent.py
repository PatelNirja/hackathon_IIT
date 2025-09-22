#!/usr/bin/env python3
"""
Test script for Community Engagement Agent with custom prompt/context
"""

import asyncio
import json
import sys
import os
from typing import Dict, Any

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.support.community_engagement_agent import CommunityEngagementAgent
from services.tools import CommunityEngagementTool


class CommunityEngagementAgentTester:
    def __init__(self):
        self.agent = CommunityEngagementAgent()
        self.tools = {
            "community": CommunityEngagementTool()
        }

    async def test_agent_with_prompt(self, prompt: str, context: Dict[str, Any] | None = None) -> Dict[str, Any]:
        print(f"\n{'='*60}")
        print("TESTING COMMUNITY ENGAGEMENT AGENT")
        print(f"{'='*60}")
        print(f"Prompt: {prompt}")
        print(f"Context: {json.dumps(context, indent=2) if context else 'None'}")
        inputs = {
            "query": prompt,
            "context": context or {},
            "tools": self.tools,
            "session_id": "test_session_community"
        }
        try:
            result = await self.agent.handle(inputs)
            print("\nRESULT:")
            print(f"Success: {bool(result)}")
            print(f"Agent: {result.get('agent', 'unknown')}")
            print(f"Keys: {list(result.keys())}")
            return result
        except Exception as e:
            print(f"Error: {e}")
            return {"success": False, "error": str(e)}


async def main():
    tester = CommunityEngagementAgentTester()
    if len(sys.argv) > 1:
        prompt = ' '.join(sys.argv[1:])
        context = {
            "farm_location": "Gujarat",
            "radius_km": 50,
            "topic": "bulk fertilizer purchase group"
        }
        await tester.test_agent_with_prompt(prompt, context)
    else:
        await tester.test_agent_with_prompt(
            "Help me find nearby farmer groups",
            {
                "farm_location": "Gujarat",
                "radius_km": 50,
                "topic": "bulk fertilizer purchase group"
            }
        )


if __name__ == "__main__":
    asyncio.run(main())


