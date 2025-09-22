#!/usr/bin/env python3
"""
Test script for Farm Layout Mapping Agent
Allows testing with custom prompts to verify agent functionality
"""

import asyncio
import json
import sys
import os
from typing import Dict, Any

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.farm_operations.farm_layout_mapping_agent import FarmLayoutMappingAgent
from services.tools import FieldMappingTool


class FarmLayoutMappingAgentTester:
    """Test class for Farm Layout Mapping Agent"""
    
    def __init__(self):
        self.agent = FarmLayoutMappingAgent()
        self.tools = {
            "field_mapping": FieldMappingTool()
        }
    
    async def test_agent_with_prompt(self, prompt: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Test the agent with a custom prompt"""
        print(f"\n{'='*60}")
        print(f"TESTING FARM LAYOUT MAPPING AGENT")
        print(f"{'='*60}")
        print(f"Prompt: {prompt}")
        print(f"Context: {json.dumps(context, indent=2) if context else 'None'}")
        print(f"{'='*60}")
        
        # Prepare inputs
        inputs = {
            "query": prompt,
            "context": context or {},
            "tools": self.tools,
            "session_id": "test_session_011"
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
                "name": "Small Farm Layout with Two Fields",
                "prompt": "Create a layout and map for my 8-acre farm",
                "context": {
                    "farm_location": "ahmedabad",
                    "total_farm_size": 8,
                    "soil_types": {"loam": 50, "clay_loam": 50},
                    "water_sources": ["canal"],
                    "planned_crops": ["wheat", "pulses"],
                    "existing_infrastructure": ["road_east", "storage_shed"],
                    "field_boundaries": [
                        {"field_id": "field_1", "polygon": [[75.0, 31.0], [75.0, 31.01], [75.01, 31.01], [75.01, 31.0]]},
                        {"field_id": "field_2", "polygon": [[75.01, 31.0], [75.01, 31.01], [75.02, 31.01], [75.02, 31.0]]}
                    ]
                }
            },
            {
                "name": "Large Farm with Irrigation Overlay",
                "prompt": "Design layout and export map for 60-acre farm",
                "context": {
                    "farm_location": "Maharashtra",
                    "total_farm_size": 60,
                    "soil_types": {"loam": 40, "sandy_loam": 60},
                    "water_sources": ["well", "pond"],
                    "planned_crops": ["maize", "cotton", "pulses"],
                    "existing_infrastructure": ["road_south"],
                    "field_boundaries": [
                        {"field_id": "field_a", "polygon": [[73.0, 19.0], [73.0, 19.02], [73.02, 19.02], [73.02, 19.0]]}
                    ]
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
        print("Enter your prompts to test the Farm Layout Mapping Agent.")
        print("Type 'quit' to exit, 'help' for context options.")
        
        while True:
            try:
                prompt = input("\nEnter your prompt: ").strip()
                
                if prompt.lower() == 'quit':
                    break
                elif prompt.lower() == 'help':
                    print("\nContext options you can specify:")
                    print("- farm_location")
                    print("- total_farm_size")
                    print("- soil_types")
                    print("- water_sources")
                    print("- planned_crops")
                    print("- existing_infrastructure")
                    print("- field_boundaries")
                    continue
                elif not prompt:
                    continue
                
                # Simple default context
                context = {
                    "farm_location": "ahmedabad",
                    "total_farm_size": 12,
                    "soil_types": {"loam": 60, "clay_loam": 40},
                    "water_sources": ["canal"],
                    "planned_crops": ["wheat", "pulses"],
                    "existing_infrastructure": ["road_east"],
                    "field_boundaries": [
                        {"field_id": "field_1", "polygon": [[75.0, 31.0], [75.0, 31.01], [75.01, 31.01], [75.01, 31.0]]}
                    ]
                }
                
                await self.test_agent_with_prompt(prompt, context)
                
            except KeyboardInterrupt:
                print("\nExiting...")
                break
            except Exception as e:
                print(f"Error: {e}")


async def main():
    """Main function"""
    tester = FarmLayoutMappingAgentTester()
    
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
