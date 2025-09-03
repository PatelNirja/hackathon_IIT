#!/usr/bin/env python3
"""
Test script for Crop Selector Agent
Allows testing with custom prompts to verify agent functionality
"""

import asyncio
import json
import sys
import os
from typing import Dict, Any

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.crop_planning.crop_selector_agent import CropSelectorAgent
from services.tools import SoilTool, WeatherTool, MarketTool, CropTool, WebScrapingTool, ClimatePredictionTool, MarketAnalysisTool


class CropSelectorAgentTester:
    """Test class for Crop Selector Agent"""
    
    def __init__(self):
        self.agent = CropSelectorAgent()
        self.tools = {
            "soil": SoilTool(),
            "weather": WeatherTool(),
            "market": MarketTool(),
            "crop": CropTool(),
            "web_scraping": WebScrapingTool(),
            "climate_prediction": ClimatePredictionTool(),
            "market_analysis": MarketAnalysisTool()
        }
    
    async def test_agent_with_prompt(self, prompt: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Test the agent with a custom prompt"""
        print(f"\n{'='*60}")
        print(f"TESTING CROP SELECTOR AGENT")
        print(f"{'='*60}")
        print(f"Prompt: {prompt}")
        print(f"Context: {json.dumps(context, indent=2) if context else 'None'}")
        print(f"{'='*60}")
        
        # Prepare inputs
        inputs = {
            "query": prompt,
            "context": context or {},
            "tools": self.tools,
            "session_id": "test_session_001"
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
                "name": "Basic Crop Selection",
                "prompt": "What crops should I plant in my farm in ahmedabad during kharif season?",
                "context": {
                    "farm_location": "ahmedabad",
                    "season": "kharif",
                    "soil_data": {
                        "ph": 7.2,
                        "npk": {"nitrogen": 45, "phosphorus": 25, "potassium": 30},
                        "organic_matter": 2.1
                    }
                }
            },
            {
                "name": "Market-Focused Selection",
                "prompt": "I want to grow crops that have good market demand and prices in Maharashtra",
                "context": {
                    "farm_location": "Maharashtra",
                    "season": "rabi",
                    "soil_data": {
                        "ph": 6.8,
                        "npk": {"nitrogen": 50, "phosphorus": 30, "potassium": 35},
                        "organic_matter": 1.8
                    }
                }
            },
            {
                "name": "Climate-Adapted Selection",
                "prompt": "What crops are best for dry climate conditions in Rajasthan?",
                "context": {
                    "farm_location": "Rajasthan",
                    "season": "summer",
                    "soil_data": {
                        "ph": 8.1,
                        "npk": {"nitrogen": 35, "phosphorus": 20, "potassium": 25},
                        "organic_matter": 1.2
                    }
                }
            },
            {
                "name": "Specific Crop Inquiry",
                "prompt": "Is wheat a good choice for my farm in Uttar Pradesh?",
                "context": {
                    "farm_location": "Uttar Pradesh",
                    "season": "rabi",
                    "soil_data": {
                        "ph": 7.5,
                        "npk": {"nitrogen": 55, "phosphorus": 35, "potassium": 40},
                        "organic_matter": 2.3
                    }
                }
            },
            {
                "name": "Profitability Focus",
                "prompt": "Which crops will give me the best profit in Karnataka this season?",
                "context": {
                    "farm_location": "Karnataka",
                    "season": "kharif",
                    "soil_data": {
                        "ph": 6.5,
                        "npk": {"nitrogen": 40, "phosphorus": 25, "potassium": 30},
                        "organic_matter": 1.9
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
        print("Enter your prompts to test the Crop Selector Agent.")
        print("Type 'quit' to exit, 'help' for context options.")
        
        while True:
            try:
                prompt = input("\nEnter your prompt: ").strip()
                
                if prompt.lower() == 'quit':
                    break
                elif prompt.lower() == 'help':
                    print("\nContext options you can specify:")
                    print("- farm_location: e.g., 'ahmedabad', 'Maharashtra'")
                    print("- season: e.g., 'kharif', 'rabi', 'summer'")
                    print("- soil_data: dict with ph, npk, organic_matter")
                    print("- area_acres: farm size in acres")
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
                    'rajasthan', 'uttar pradesh', 'west bengal', 'bihar', 'andhra pradesh']
        for location in locations:
            if location in prompt_lower:
                context['farm_location'] = location.title()
                break
        
        # Extract season
        seasons = ['kharif', 'rabi', 'summer', 'winter', 'monsoon']
        for season in seasons:
            if season in prompt_lower:
                context['season'] = season
                break
        
        # Default soil data if not specified
        if 'soil_data' not in context:
            context['soil_data'] = {
                "ph": 7.0,
                "npk": {"nitrogen": 45, "phosphorus": 25, "potassium": 30},
                "organic_matter": 2.0
            }
        
        return context


async def main():
    """Main function"""
    tester = CropSelectorAgentTester()
    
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
