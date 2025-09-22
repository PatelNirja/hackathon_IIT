#!/usr/bin/env python3
"""
Test script for Seed Selection Agent
Allows testing with custom prompts to verify agent functionality
"""

import asyncio
import json
import sys
import os
from typing import Dict, Any

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.crop_planning.seed_selection_agent import SeedSelectionAgent
from services.tools import GeneticDatabaseTool, SoilSuitabilityTool, YieldPredictionTool, MarketTool


class SeedSelectionAgentTester:
    """Test class for Seed Selection Agent"""
    
    def __init__(self):
        self.agent = SeedSelectionAgent()
        self.tools = {
            "genetic_database": GeneticDatabaseTool(),
            "soil_suitability": SoilSuitabilityTool(),
            "yield_prediction": YieldPredictionTool(),
            "market": MarketTool()
        }
    
    async def test_agent_with_prompt(self, prompt: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Test the agent with a custom prompt"""
        print(f"\n{'='*60}")
        print(f"TESTING SEED SELECTION AGENT")
        print(f"{'='*60}")
        print(f"Prompt: {prompt}")
        print(f"Context: {json.dumps(context, indent=2) if context else 'None'}")
        print(f"{'='*60}")
        
        # Prepare inputs
        inputs = {
            "query": prompt,
            "context": context or {},
            "tools": self.tools,
            "session_id": "test_session_002"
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
                "name": "High Yield Wheat Varieties",
                "prompt": "What are the best wheat varieties for high yield in ahmedabad?",
                "context": {
                    "farm_location": "ahmedabad",
                    "crop": "wheat",
                    "preferences": {
                        "goal": "high_yield",
                        "budget": "medium"
                    },
                    "soil_data": {
                        "ph": 7.2,
                        "npk": {"nitrogen": 45, "phosphorus": 25, "potassium": 30},
                        "organic_matter": 2.1
                    }
                }
            },
            {
                "name": "Disease Resistant Rice",
                "prompt": "Which rice varieties are disease resistant for Tamil Nadu?",
                "context": {
                    "farm_location": "Tamil Nadu",
                    "crop": "rice",
                    "preferences": {
                        "goal": "disease_resistant",
                        "budget": "low"
                    },
                    "soil_data": {
                        "ph": 6.8,
                        "npk": {"nitrogen": 50, "phosphorus": 30, "potassium": 35},
                        "organic_matter": 1.8
                    }
                }
            },
            {
                "name": "GMO Maize Selection",
                "prompt": "I want to grow GMO maize varieties in Maharashtra",
                "context": {
                    "farm_location": "Maharashtra",
                    "crop": "maize",
                    "preferences": {
                        "goal": "high_yield",
                        "budget": "high"
                    },
                    "soil_data": {
                        "ph": 7.0,
                        "npk": {"nitrogen": 55, "phosphorus": 35, "potassium": 40},
                        "organic_matter": 2.3
                    }
                }
            },
            {
                "name": "Budget-Friendly Cotton",
                "prompt": "What are affordable cotton varieties for Gujarat?",
                "context": {
                    "farm_location": "Gujarat",
                    "crop": "cotton",
                    "preferences": {
                        "goal": "high_yield",
                        "budget": "low"
                    },
                    "soil_data": {
                        "ph": 8.1,
                        "npk": {"nitrogen": 35, "phosphorus": 20, "potassium": 25},
                        "organic_matter": 1.2
                    }
                }
            },
            {
                "name": "Traditional Varieties",
                "prompt": "I prefer traditional seed varieties for organic farming in Karnataka",
                "context": {
                    "farm_location": "Karnataka",
                    "crop": "wheat",
                    "preferences": {
                        "goal": "organic",
                        "budget": "medium"
                    },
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
        print("Enter your prompts to test the Seed Selection Agent.")
        print("Type 'quit' to exit, 'help' for context options.")
        
        while True:
            try:
                prompt = input("\nEnter your prompt: ").strip()
                
                if prompt.lower() == 'quit':
                    break
                elif prompt.lower() == 'help':
                    print("\nContext options you can specify:")
                    print("- farm_location: e.g., 'ahmedabad', 'Maharashtra'")
                    print("- crop: e.g., 'wheat', 'rice', 'maize'")
                    print("- preferences.goal: 'high_yield', 'disease_resistant', 'organic'")
                    print("- preferences.budget: 'low', 'medium', 'high'")
                    print("- soil_data: dict with ph, npk, organic_matter")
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
        
        # Extract crop
        crops = ['wheat', 'rice', 'maize', 'cotton', 'sugarcane', 'groundnut', 'soybean', 
                'barley', 'mustard', 'chickpea', 'lentil', 'potato', 'onion', 'tomato']
        for crop in crops:
            if crop in prompt_lower:
                context['crop'] = crop
                break
        
        # Extract goal
        if 'high yield' in prompt_lower or 'high-yield' in prompt_lower:
            context['preferences'] = {"goal": "high_yield", "budget": "medium"}
        elif 'disease resistant' in prompt_lower or 'disease-resistant' in prompt_lower:
            context['preferences'] = {"goal": "disease_resistant", "budget": "medium"}
        elif 'organic' in prompt_lower:
            context['preferences'] = {"goal": "organic", "budget": "medium"}
        elif 'gmo' in prompt_lower:
            context['preferences'] = {"goal": "high_yield", "budget": "high"}
        elif 'traditional' in prompt_lower:
            context['preferences'] = {"goal": "traditional", "budget": "low"}
        else:
            context['preferences'] = {"goal": "high_yield", "budget": "medium"}
        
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
    tester = SeedSelectionAgentTester()
    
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
