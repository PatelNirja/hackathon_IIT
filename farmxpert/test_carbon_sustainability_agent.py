#!/usr/bin/env python3
"""
Test script for Carbon Sustainability Agent with custom prompt/context
"""

import asyncio
import json
import sys
import os
from typing import Dict, Any

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.analytics.carbon_sustainability_agent import CarbonSustainabilityAgent
from services.tools import CarbonSustainabilityTool


class CarbonSustainabilityAgentTester:
    def __init__(self):
        self.agent = CarbonSustainabilityAgent()
        self.tools = {
            "carbon_sustainability": CarbonSustainabilityTool()
        }

    async def test_agent_with_prompt(self, prompt: str, context: Dict[str, Any] | None = None) -> Dict[str, Any]:
        print(f"\n{'='*60}")
        print("TESTING CARBON SUSTAINABILITY AGENT")
        print(f"{'='*60}")
        print(f"Prompt: {prompt}")
        print(f"Context: {json.dumps(context, indent=2) if context else 'None'}")
        inputs = {
            "query": prompt,
            "context": context or {},
            "tools": self.tools,
            "session_id": "test_session_carbon"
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
    tester = CarbonSustainabilityAgentTester()
    if len(sys.argv) > 1:
        prompt = ' '.join(sys.argv[1:])
        context = {
            "farm_size": 12,
            "current_practices": {"tillage": "reduced", "cover_crops": "occasional", "residue_management": "incorporation"},
            "equipment_usage": {"tractor": {"hours_per_year": 120}},
            "fertilizer_usage": {"nitrogen": {"kg_per_acre": 50}}
        }
        await tester.test_agent_with_prompt(prompt, context)
    else:
        await tester.test_agent_with_prompt(
            "How can I reduce my farm's carbon footprint and get credits?",
            {
                "farm_size": 12,
                "current_practices": {"tillage": "reduced", "cover_crops": "occasional", "residue_management": "incorporation"},
                "equipment_usage": {"tractor": {"hours_per_year": 120}},
                "fertilizer_usage": {"nitrogen": {"kg_per_acre": 50}}
            }
        )


if __name__ == "__main__":
    asyncio.run(main())


