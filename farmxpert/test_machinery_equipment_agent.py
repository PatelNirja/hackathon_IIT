#!/usr/bin/env python3
"""
Test script for Machinery & Equipment Agent
Allows testing with custom prompts to verify agent functionality
"""

import asyncio
import json
import sys
import os
from typing import Dict, Any

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.farm_operations.machinery_equipment_agent import MachineryEquipmentAgent
from services.tools import MaintenanceTrackerTool, PredictiveMaintenanceTool


class MachineryEquipmentAgentTester:
    """Test class for Machinery & Equipment Agent"""
    
    def __init__(self):
        self.agent = MachineryEquipmentAgent()
        self.tools = {
            "maintenance_tracker": MaintenanceTrackerTool(),
            "predictive_maintenance": PredictiveMaintenanceTool()
        }
    
    async def test_agent_with_prompt(self, prompt: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Test the agent with a custom prompt"""
        print(f"\n{'='*60}")
        print(f"TESTING MACHINERY & EQUIPMENT AGENT")
        print(f"{'='*60}")
        print(f"Prompt: {prompt}")
        print(f"Context: {json.dumps(context, indent=2) if context else 'None'}")
        print(f"{'='*60}")
        
        # Prepare inputs
        inputs = {
            "query": prompt,
            "context": context or {},
            "tools": self.tools,
            "session_id": "test_session_010"
        }
        
        try:
            # Execute the agent
            result = await self.agent.handle(inputs)
            
            # Display results
            print(f"\nRESULT:")
            print(f"Success: {result.get('success', False)}")
            print(f"Agent: {result.get('agent', 'Unknown')}")
            print(f"Response: {result.get('response', 'No response')}")
            
            if result.get('data'):
                print(f"\nData Summary:")
                data = result['data']
                for key, value in data.items():
                    if isinstance(value, dict) and len(str(value)) > 100:
                        print(f"  {key}: {type(value).__name__} (large data)")
                    else:
                        print(f"  {key}: {value}")
            
            if result.get('metadata'):
                print(f"\nMetadata:")
                for key, value in result['metadata'].items():
                    print(f"  {key}: {value}")
            
            return result
            
        except Exception as e:
            print(f"\nERROR: {str(e)}")
            return {"success": False, "error": str(e)}
    
    async def run_predefined_tests(self):
        """Run a set of predefined tests"""
        test_cases = [
            {
                "name": "Small Farm Equipment Plan",
                "prompt": "What equipment do I need for a 20-acre farm?",
                "context": {
                    "farm_size": 20,
                    "available_equipment": ["tractor", "sprayer"],
                    "current_tasks": ["spraying", "soil_preparation"],
                    "budget": 40000,
                    "usage_stats": {"tractor_hours": 200, "sprayer_hours": 120},
                    "telemetry": {"tractor": {"engine_temp": [85, 90, 88]}},
                    "equipment_meta": [{"name": "tractor", "age_years": 5}]
                }
            },
            {
                "name": "Large Farm Predictive Maintenance",
                "prompt": "Create a maintenance plan for my 150-acre farm",
                "context": {
                    "farm_size": 150,
                    "available_equipment": ["tractor", "harvester", "irrigation_system"],
                    "current_tasks": ["harvesting", "irrigation"],
                    "budget": 200000,
                    "usage_stats": {"harvester_hours": 600},
                    "telemetry": {"harvester": {"belt_vibration": [0.2, 0.5, 0.8]}},
                    "equipment_meta": [{"name": "harvester", "age_years": 3}],
                    "spare_inventory": {"belts": 2, "filters": 5}
                }
            }
        ]
        
        print(f"\n{'='*80}")
        print(f"RUNNING PREDEFINED TESTS")
        print(f"{'='*80}")
        
        results = []
        for i, test_case in enumerate(test_cases, 1):
            print(f"\n\nTest {i}: {test_case['name']}")
            result = await self.test_agent_with_prompt(
                test_case['prompt'], 
                test_case['context']
            )
            results.append({
                "test_name": test_case['name'],
                "success": result.get('success', False),
                "response_length": len(result.get('response', '')),
                "tools_used": result.get('metadata', {}).get('tools_used', [])
            })
        
        # Summary
        print(f"\n\n{'='*80}")
        print(f"TEST SUMMARY")
        print(f"{'='*80}")
        successful_tests = sum(1 for r in results if r['success'])
        print(f"Successful tests: {successful_tests}/{len(results)}")
        
        for result in results:
            status = "✓" if result['success'] else "✗"
            print(f"{status} {result['test_name']}: {result['response_length']} chars, tools: {result['tools_used']}")
    
    async def interactive_test(self):
        """Interactive testing mode"""
        print(f"\n{'='*80}")
        print(f"INTERACTIVE TESTING MODE")
        print(f"{'='*80}")
        print("Enter your prompts to test the Machinery & Equipment Agent.")
        print("Type 'quit' to exit, 'help' for context options.")
        
        while True:
            try:
                prompt = input("\nEnter your prompt: ").strip()
                
                if prompt.lower() == 'quit':
                    break
                elif prompt.lower() == 'help':
                    print("\nContext options you can specify:")
                    print("- farm_size: acreage")
                    print("- available_equipment: list of equipment")
                    print("- current_tasks: list of tasks")
                    print("- budget: available budget")
                    print("- usage_stats: hours and usage data")
                    print("- telemetry: sensor data")
                    print("- equipment_meta: list with age/metadata")
                    print("- spare_inventory: parts on hand")
                    continue
                elif not prompt:
                    continue
                
                # Simple context defaults
                context = {
                    "farm_size": 50,
                    "available_equipment": ["tractor", "sprayer"],
                    "current_tasks": ["spraying"],
                    "budget": 60000,
                    "usage_stats": {"tractor_hours": 250},
                    "telemetry": {"tractor": {"oil_pressure": [45, 47, 44]}},
                    "equipment_meta": [{"name": "tractor", "age_years": 4}]
                }
                
                await self.test_agent_with_prompt(prompt, context)
                
            except KeyboardInterrupt:
                print("\nExiting...")
                break
            except Exception as e:
                print(f"Error: {e}")


async def main():
    """Main function"""
    tester = MachineryEquipmentAgentTester()
    
    if len(sys.argv) > 1:
        if sys.argv[1] == '--interactive':
            await tester.interactive_test()
        elif sys.argv[1] == '--predefined':
            await tester.run_predefined_tests()
        else:
            # Custom prompt from command line
            prompt = ' '.join(sys.argv[1:])
            await tester.test_agent_with_prompt(prompt, None)
    else:
        # Run predefined tests by default
        await tester.run_predefined_tests()


if __name__ == "__main__":
    asyncio.run(main())
