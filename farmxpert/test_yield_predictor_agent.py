#!/usr/bin/env python3
"""
Test script for Yield Predictor Agent
Allows testing with custom prompts to verify agent functionality
"""

import asyncio
import json
import sys
import os
from typing import Dict, Any

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.analytics.yield_predictor_agent import YieldPredictorAgent
from services.tools import YieldModelTool


class YieldPredictorAgentTester:
    """Test class for Yield Predictor Agent"""
    
    def __init__(self):
        self.agent = YieldPredictorAgent()
        self.tools = {
            "yield_model": YieldModelTool()
        }
    
    async def test_agent_with_prompt(self, prompt: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Test the agent with a custom prompt"""
        print(f"\n{'='*60}")
        print(f"TESTING YIELD PREDICTOR AGENT")
        print(f"{'='*60}")
        print(f"Prompt: {prompt}")
        print(f"Context: {json.dumps(context, indent=2) if context else 'None'}")
        print(f"{'='*60}")
        
        # Prepare inputs
        inputs = {
            "query": prompt,
            "context": context or {},
            "tools": self.tools,
            "session_id": "test_session_012"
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
                "name": "Wheat Yield Prediction",
                "prompt": "Predict yield for wheat this season",
                "context": {
                    "farm_location": "ahmedabad",
                    "crops": ["wheat"],
                    "soil_data": {"ph": 7.2, "npk": {"nitrogen": 120, "phosphorus": 25, "potassium": 30}},
                    "weather_forecast": {"average_temperature": 26, "total_rainfall": 110, "drought_days": 5},
                    "historical_yields": {"wheat": [2.3, 2.6, 2.7]},
                    "field_conditions": {"slope": "gentle", "drainage": "good", "field_size_acres": 10},
                    "management_practices": {"irrigation": "sprinkler", "fertilizer_timing": "optimal", "pest_management": "integrated"}
                }
            },
            {
                "name": "Rice Yield Prediction",
                "prompt": "Forecast yield for rice next month",
                "context": {
                    "farm_location": "Tamil Nadu",
                    "crops": ["rice"],
                    "soil_data": {"ph": 6.5, "npk": {"nitrogen": 160, "phosphorus": 35, "potassium": 40}},
                    "weather_forecast": {"average_temperature": 29, "total_rainfall": 180, "drought_days": 2},
                    "historical_yields": {"rice": [2.5, 2.9, 3.0]},
                    "field_conditions": {"slope": "flat", "drainage": "poor", "field_size_acres": 8},
                    "management_practices": {"irrigation": "flood", "fertilizer_timing": "standard", "pest_management": "conventional"}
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
        print("Enter your prompts to test the Yield Predictor Agent.")
        print("Type 'quit' to exit, 'help' for context options.")
        
        while True:
            try:
                prompt = input("\nEnter your prompt: ").strip()
                
                if prompt.lower() == 'quit':
                    break
                elif prompt.lower() == 'help':
                    print("\nContext options you can specify:")
                    print("- farm_location")
                    print("- crops")
                    print("- soil_data")
                    print("- weather_forecast")
                    print("- historical_yields")
                    print("- field_conditions")
                    print("- management_practices")
                    continue
                elif not prompt:
                    continue
                
                # Simple default context
                context = {
                    "farm_location": "ahmedabad",
                    "crops": ["wheat"],
                    "soil_data": {"ph": 7.0, "npk": {"nitrogen": 130, "phosphorus": 30, "potassium": 35}},
                    "weather_forecast": {"average_temperature": 27, "total_rainfall": 100, "drought_days": 3},
                    "historical_yields": {"wheat": [2.2, 2.4, 2.6]},
                    "field_conditions": {"slope": "gentle", "drainage": "good", "field_size_acres": 9},
                    "management_practices": {"irrigation": "drip", "fertilizer_timing": "optimal", "pest_management": "integrated"}
                }
                
                await self.test_agent_with_prompt(prompt, context)
                
            except KeyboardInterrupt:
                print("\nExiting...")
                break
            except Exception as e:
                print(f"Error: {e}")


async def main():
    """Main function"""
    tester = YieldPredictorAgentTester()
    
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
