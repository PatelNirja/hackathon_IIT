#!/usr/bin/env python3
"""
Test script for Growth Stage Monitor Agent
Allows testing with custom prompts to verify agent functionality
"""

import asyncio
import json
import sys
import os
from typing import Dict, Any

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.crop_planning.growth_stage_monitor_agent import GrowthStageMonitorAgent
from services.tools import SatelliteImageProcessingTool, DroneImageProcessingTool, GrowthStagePredictionTool, CropTool


class GrowthStageMonitorAgentTester:
    """Test class for Growth Stage Monitor Agent"""
    
    def __init__(self):
        self.agent = GrowthStageMonitorAgent()
        self.tools = {
            "satellite_image_processing": SatelliteImageProcessingTool(),
            "drone_image_processing": DroneImageProcessingTool(),
            "growth_stage_prediction": GrowthStagePredictionTool(),
            "crop": CropTool()
        }
    
    async def test_agent_with_prompt(self, prompt: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Test the agent with a custom prompt"""
        print(f"\n{'='*60}")
        print(f"TESTING GROWTH STAGE MONITOR AGENT")
        print(f"{'='*60}")
        print(f"Prompt: {prompt}")
        print(f"Context: {json.dumps(context, indent=2) if context else 'None'}")
        print(f"{'='*60}")
        
        # Prepare inputs
        inputs = {
            "query": prompt,
            "context": context or {},
            "tools": self.tools,
            "session_id": "test_session_008"
        }
        
        try:
            # Execute the agent
            result = await self.agent.handle(inputs)
            
            # Display results
            print(f"\nRESULT:")
            print(f"Success: {result.get('success', False)}")
            print(f"Agent: {result.get('agent', 'Unknown')}")
            print(f"Response: {result.get('response', 'No response')}")
            
            if result.get('recommendations'):
                print(f"\nRecommendations:")
                for i, rec in enumerate(result['recommendations'], 1):
                    print(f"  {i}. {rec}")
            
            if result.get('warnings'):
                print(f"\nWarnings:")
                for i, warning in enumerate(result['warnings'], 1):
                    print(f"  {i}. {warning}")
            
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
                "name": "Wheat Vegetative Stage",
                "prompt": "What growth stage is my wheat crop in?",
                "context": {
                    "farm_location": "ahmedabad",
                    "crop": "wheat",
                    "planting_date": "2024-01-01",
                    "satellite_data": {
                        "ndvi": 0.65,
                        "image_date": "2024-02-05",
                        "coverage": "full"
                    },
                    "drone_data": {
                        "resolution": "high",
                        "notes": "Uniform canopy, minor weeds",
                        "thermal": "normal"
                    },
                    "environmental_data": {
                        "temperature": 24,
                        "humidity": 70,
                        "rainfall": "moderate"
                    },
                    "historical_data": {
                        "avg_ndvi": 0.58,
                        "stage": "seedling",
                        "yield_last_year": "good"
                    }
                }
            },
            {
                "name": "Rice Flowering Stage",
                "prompt": "Is my rice crop developing normally?",
                "context": {
                    "farm_location": "Tamil Nadu",
                    "crop": "rice",
                    "planting_date": "2023-12-15",
                    "satellite_data": {
                        "ndvi": 0.72,
                        "image_date": "2024-02-10",
                        "coverage": "partial"
                    },
                    "drone_data": {
                        "resolution": "high",
                        "notes": "Flowering observed; northern field heat stress",
                        "thermal": "hotspots"
                    },
                    "environmental_data": {
                        "temperature": 29,
                        "humidity": 80,
                        "rainfall": "frequent"
                    },
                    "historical_data": {
                        "avg_ndvi": 0.68,
                        "stage": "vegetative",
                        "yield_last_year": "average"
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
        print("Enter your prompts to test the Growth Stage Monitor Agent.")
        print("Type 'quit' to exit, 'help' for context options.")
        
        while True:
            try:
                prompt = input("\nEnter your prompt: ").strip()
                
                if prompt.lower() == 'quit':
                    break
                elif prompt.lower() == 'help':
                    print("\nContext options you can specify:")
                    print("- farm_location: e.g., 'ahmedabad', 'Tamil Nadu'")
                    print("- crop: e.g., 'wheat', 'rice', 'maize'")
                    print("- planting_date: YYYY-MM-DD")
                    print("- satellite_data: dict with ndvi and metadata")
                    print("- drone_data: dict with resolution, notes, thermal")
                    print("- environmental_data: dict with temperature, humidity, rainfall")
                    print("- historical_data: dict with averages and past stages")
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
        context = {}
        prompt_lower = prompt.lower()
        
        # Extract location
        locations = ['ahmedabad', 'maharashtra', 'karnataka', 'tamil nadu', 'gujarat', 
                    'rajasthan', 'uttar pradesh', 'west bengal', 'bihar', 'andhra pradesh', 'haryana']
        for location in locations:
            if location in prompt_lower:
                context['farm_location'] = location.title()
                break
        
        # Extract crop
        crops = ['wheat', 'rice', 'maize', 'cotton', 'sugarcane', 'groundnut', 'soybean']
        for crop in crops:
            if crop in prompt_lower:
                context['crop'] = crop
                break
        
        # Default planting date
        if 'planting_date' not in context:
            context['planting_date'] = '2024-01-01'
        
        # Default satellite data
        if 'satellite_data' not in context:
            context['satellite_data'] = {"ndvi": 0.6, "image_date": "2024-02-01", "coverage": "partial"}
        
        # Default drone data
        if 'drone_data' not in context:
            context['drone_data'] = {"resolution": "medium", "notes": "", "thermal": "normal"}
        
        # Default environmental data
        if 'environmental_data' not in context:
            context['environmental_data'] = {"temperature": 26, "humidity": 70, "rainfall": "normal"}
        
        # Default historical data
        if 'historical_data' not in context:
            context['historical_data'] = {"avg_ndvi": 0.55, "stage": "seedling"}
        
        return context


async def main():
    """Main function"""
    tester = GrowthStageMonitorAgentTester()
    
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
