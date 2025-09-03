#!/usr/bin/env python3
"""
Test script for Task Scheduler Agent
Allows testing with custom prompts to verify agent functionality
"""

import asyncio
import json
import sys
import os
from typing import Dict, Any

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.farm_operations.task_scheduler_agent import TaskSchedulerAgent
from services.tools import TaskPrioritizationTool, RealTimeTrackingTool, WeatherAPITool


class TaskSchedulerAgentTester:
    """Test class for Task Scheduler Agent"""
    
    def __init__(self):
        self.agent = TaskSchedulerAgent()
        self.tools = {
            "task_prioritization": TaskPrioritizationTool(),
            "real_time_tracking": RealTimeTrackingTool(),
            "weather_api": WeatherAPITool()
        }
    
    async def test_agent_with_prompt(self, prompt: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Test the agent with a custom prompt"""
        print(f"\n{'='*60}")
        print(f"TESTING TASK SCHEDULER AGENT")
        print(f"{'='*60}")
        print(f"Prompt: {prompt}")
        print(f"Context: {json.dumps(context, indent=2) if context else 'None'}")
        print(f"{'='*60}")
        
        # Prepare inputs
        inputs = {
            "query": prompt,
            "context": context or {},
            "tools": self.tools,
            "session_id": "test_session_009"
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
                "name": "Weekly Task Prioritization",
                "prompt": "Prioritize my tasks for this week",
                "context": {
                    "farm_location": "ahmedabad",
                    "tasks": [
                        {"id": 1, "title": "Irrigation", "duration_hours": 4},
                        {"id": 2, "title": "Weeding", "duration_hours": 3},
                        {"id": 3, "title": "Planting", "duration_hours": 6}
                    ],
                    "resources": {
                        "labor": 4,
                        "machinery": ["tractor", "sprayer"],
                        "budget": 10000
                    },
                    "constraints": {
                        "deadline": "2024-02-20",
                        "objective": "minimize_lateness"
                    },
                    "board_info": {
                        "provider": "trello",
                        "board": "Farm Ops"
                    }
                }
            },
            {
                "name": "Weather-aware Scheduling",
                "prompt": "Create a schedule considering rain",
                "context": {
                    "farm_location": "Maharashtra",
                    "tasks": [
                        {"id": 4, "title": "Fertilizer Application", "duration_hours": 2},
                        {"id": 5, "title": "Spraying", "duration_hours": 3}
                    ],
                    "resources": {
                        "labor": 3,
                        "machinery": ["sprayer"],
                        "budget": 5000
                    },
                    "constraints": {
                        "deadline": "2024-02-18",
                        "objective": "minimize_risk"
                    },
                    "board_info": {
                        "provider": "trello",
                        "board": "Monsoon Ops"
                    }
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
        print("Enter your prompts to test the Task Scheduler Agent.")
        print("Type 'quit' to exit, 'help' for context options.")
        
        while True:
            try:
                prompt = input("\nEnter your prompt: ").strip()
                
                if prompt.lower() == 'quit':
                    break
                elif prompt.lower() == 'help':
                    print("\nContext options you can specify:")
                    print("- farm_location: e.g., 'ahmedabad', 'Maharashtra'")
                    print("- tasks: list of tasks with durations")
                    print("- resources: labor, machinery, budget")
                    print("- constraints: deadline/objective")
                    print("- board_info: provider and board name")
                    continue
                elif not prompt:
                    continue
                
                # Simple context based on prompt
                context = self._extract_context_from_prompt(prompt)
                
                await self.test_agent_with_prompt(prompt, context)
                
            except KeyboardInterrupt:
                print("\nExiting...")
                break
            except Exception as e:
                print(f"Error: {e}")
    
    def _extract_context_from_prompt(self, prompt: str) -> Dict[str, Any]:
        """Extract basic context from prompt"""
        context = {
            "farm_location": "ahmedabad",
            "tasks": [
                {"id": 1, "title": "Irrigation", "duration_hours": 4},
                {"id": 2, "title": "Weeding", "duration_hours": 3}
            ],
            "resources": {"labor": 4, "machinery": ["tractor"], "budget": 8000},
            "constraints": {"deadline": "2024-02-20", "objective": "minimize_lateness"},
            "board_info": {"provider": "trello", "board": "Farm Ops"}
        }
        return context


async def main():
    """Main function"""
    tester = TaskSchedulerAgentTester()
    
    if len(sys.argv) > 1:
        if sys.argv[1] == '--interactive':
            await tester.interactive_test()
        elif sys.argv[1] == '--predefined':
            await tester.run_predefined_tests()
        else:
            # Custom prompt from command line
            prompt = ' '.join(sys.argv[1:])
            context = tester._extract_context_from_prompt(prompt)
            await tester.test_agent_with_prompt(prompt, context)
    else:
        # Run predefined tests by default
        await tester.run_predefined_tests()


if __name__ == "__main__":
    asyncio.run(main())
