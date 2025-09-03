#!/usr/bin/env python3
"""
Test script for Logistics & Storage Agent with custom prompt/context
"""

import asyncio
import json
import sys
import os
from typing import Dict, Any

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.supply_chain.logistics_storage_agent import LogisticsStorageAgent
from services.tools import LogisticsTool, WeatherTool, MarketTool


class LogisticsStorageAgentTester:
    def __init__(self):
        self.agent = LogisticsStorageAgent()
        self.tools = {
            "logistics": LogisticsTool(),
            "weather": WeatherTool(),
            "market": MarketTool(),
        }

    async def test_agent_with_prompt(self, prompt: str, context: Dict[str, Any] | None = None) -> Dict[str, Any]:
        print(f"\n{'='*60}")
        print("TESTING LOGISTICS & STORAGE AGENT")
        print(f"{'='*60}")
        print(f"Prompt: {prompt}")
        print(f"Context: {json.dumps(context, indent=2) if context else 'None'}")
        inputs = {
            "query": prompt,
            "context": context or {},
            "tools": self.tools,
            "session_id": "test_session_log_storage"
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
    tester = LogisticsStorageAgentTester()
    if len(sys.argv) > 1:
        prompt = ' '.join(sys.argv[1:])
        context = {
            "farm_location": "ahmedabad",
            "crops": ["wheat", "maize"],
            "harvest_quantity": {"wheat": 12, "maize": 6},
            "storage_capacity": 10
        }
        await tester.test_agent_with_prompt(prompt, context)
    else:
        await tester.test_agent_with_prompt(
            "Plan storage and transport after harvest",
            {
                "farm_location": "ahmedabad",
                "crops": ["wheat", "maize"],
                "harvest_quantity": {"wheat": 12, "maize": 6},
                "storage_capacity": 10
            }
        )


if __name__ == "__main__":
    asyncio.run(main())


