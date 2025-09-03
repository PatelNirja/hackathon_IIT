#!/usr/bin/env python3
"""
Test script for Input Procurement Agent with custom prompt/context
"""

import asyncio
import json
import sys
import os
from typing import Dict, Any

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.supply_chain.input_procurement_agent import InputProcurementAgent
from services.tools import ProcurementTool, MarketTool


class InputProcurementAgentTester:
    def __init__(self):
        self.agent = InputProcurementAgent()
        self.tools = {
            "procurement": ProcurementTool(),
            "market": MarketTool()
        }

    async def test_agent_with_prompt(self, prompt: str, context: Dict[str, Any] | None = None) -> Dict[str, Any]:
        print(f"\n{'='*60}")
        print("TESTING INPUT PROCUREMENT AGENT")
        print(f"{'='*60}")
        print(f"Prompt: {prompt}")
        print(f"Context: {json.dumps(context, indent=2) if context else 'None'}")
        inputs = {
            "query": prompt,
            "context": context or {},
            "tools": self.tools,
            "session_id": "test_session_procurement"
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
    tester = InputProcurementAgentTester()
    if len(sys.argv) > 1:
        prompt = ' '.join(sys.argv[1:])
        context = {
            "farm_location": "Haryana",
            "required_inputs": ["seeds", "fertilizers"],
            "farm_size": 5,
            "budget": 50000,
            "season": "rabi"
        }
        await tester.test_agent_with_prompt(prompt, context)
    else:
        await tester.test_agent_with_prompt(
            "Find cheapest quality inputs and when to buy",
            {
                "farm_location": "Haryana",
                "required_inputs": ["seeds", "fertilizers"],
                "farm_size": 5,
                "budget": 50000,
                "season": "rabi"
            }
        )


if __name__ == "__main__":
    asyncio.run(main())


