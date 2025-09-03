#!/usr/bin/env python3
"""
Test script for Weather Watcher Agent
Allows testing with custom prompts to verify agent functionality
"""

import asyncio
import json
import sys
import os
from typing import Dict, Any

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.crop_planning.weather_watcher_agent import WeatherWatcherAgent
from services.tools import WeatherMonitoringTool, AlertSystemTool, WeatherTool


class WeatherWatcherAgentTester:
    """Test class for Weather Watcher Agent"""
    
    def __init__(self):
        self.agent = WeatherWatcherAgent()
        self.tools = {
            "weather_monitoring": WeatherMonitoringTool(),
            "alert_system": AlertSystemTool(),
            "weather": WeatherTool()
        }
    
    async def test_agent_with_prompt(self, prompt: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Test the agent with a custom prompt"""
        print(f"\n{'='*60}")
        print(f"TESTING WEATHER WATCHER AGENT")
        print(f"{'='*60}")
        print(f"Prompt: {prompt}")
        print(f"Context: {json.dumps(context, indent=2) if context else 'None'}")
        print(f"{'='*60}")
        
        # Prepare inputs
        inputs = {
            "query": prompt,
            "context": context or {},
            "tools": self.tools,
            "session_id": "test_session_007"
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
                "name": "Fertilizer Application Weather Check",
                "prompt": "Should I apply fertilizer today?",
                "context": {
                    "farm_location": "ahmedabad",
                    "planned_activities": ["fertilizer_application"],
                    "farmer_contacts": {
                        "phone": "+91-9876543210",
                        "email": "farmer@example.com",
                        "preferred_channel": "SMS"
                    },
                    "alert_preferences": {
                        "rain_alerts": True,
                        "wind_alerts": True,
                        "temperature_alerts": True
                    }
                }
            },
            {
                "name": "Pesticide Spraying Weather Window",
                "prompt": "When is the best time to spray pesticides?",
                "context": {
                    "farm_location": "Maharashtra",
                    "planned_activities": ["pesticide_spraying"],
                    "farmer_contacts": {
                        "phone": "+91-9876543211",
                        "email": "farmer2@example.com",
                        "preferred_channel": "email"
                    },
                    "alert_preferences": {
                        "wind_alerts": True,
                        "humidity_alerts": True
                    }
                }
            },
            {
                "name": "Harvest Weather Planning",
                "prompt": "Is it safe to harvest my wheat crop today?",
                "context": {
                    "farm_location": "Haryana",
                    "planned_activities": ["harvesting"],
                    "farmer_contacts": {
                        "phone": "+91-9876543212",
                        "email": "farmer3@example.com",
                        "preferred_channel": "SMS"
                    },
                    "alert_preferences": {
                        "rain_alerts": True,
                        "storm_alerts": True
                    }
                }
            },
            {
                "name": "Irrigation Weather Check",
                "prompt": "Should I irrigate my rice field today?",
                "context": {
                    "farm_location": "Tamil Nadu",
                    "planned_activities": ["irrigation"],
                    "farmer_contacts": {
                        "phone": "+91-9876543213",
                        "email": "farmer4@example.com",
                        "preferred_channel": "SMS"
                    },
                    "alert_preferences": {
                        "rain_alerts": True,
                        "humidity_alerts": True
                    }
                }
            },
            {
                "name": "Field Preparation Weather",
                "prompt": "Is today good for field preparation work?",
                "context": {
                    "farm_location": "Karnataka",
                    "planned_activities": ["field_preparation", "plowing"],
                    "farmer_contacts": {
                        "phone": "+91-9876543214",
                        "email": "farmer5@example.com",
                        "preferred_channel": "email"
                    },
                    "alert_preferences": {
                        "wind_alerts": True,
                        "temperature_alerts": True
                    }
                }
            },
            {
                "name": "Storm Warning Alert",
                "prompt": "I heard there might be a storm coming",
                "context": {
                    "farm_location": "Gujarat",
                    "planned_activities": ["general_farming"],
                    "farmer_contacts": {
                        "phone": "+91-9876543215",
                        "email": "farmer6@example.com",
                        "preferred_channel": "SMS"
                    },
                    "alert_preferences": {
                        "storm_alerts": True,
                        "emergency_alerts": True
                    },
                    "alert_types": ["storm", "rain", "wind"]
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
        print("Enter your prompts to test the Weather Watcher Agent.")
        print("Type 'quit' to exit, 'help' for context options.")
        
        while True:
            try:
                prompt = input("\nEnter your prompt: ").strip()
                
                if prompt.lower() == 'quit':
                    break
                elif prompt.lower() == 'help':
                    print("\nContext options you can specify:")
                    print("- farm_location: e.g., 'ahmedabad', 'Maharashtra'")
                    print("- planned_activities: list of farming activities")
                    print("- farmer_contacts: dict with phone, email, preferred_channel")
                    print("- alert_preferences: dict with alert types and settings")
                    print("- alert_types: list of alert types to monitor")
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
        
        # Extract planned activities
        activities = []
        activity_keywords = ['fertilizer', 'pesticide', 'harvest', 'irrigation', 'plowing', 'planting', 'spraying']
        for keyword in activity_keywords:
            if keyword in prompt_lower:
                activities.append(keyword)
        
        if activities:
            context['planned_activities'] = activities
        
        # Default farmer contacts if not specified
        if 'farmer_contacts' not in context:
            context['farmer_contacts'] = {
                "phone": "+91-9876543210",
                "email": "farmer@example.com",
                "preferred_channel": "SMS"
            }
        
        # Default alert preferences if not specified
        if 'alert_preferences' not in context:
            context['alert_preferences'] = {
                "rain_alerts": True,
                "wind_alerts": True,
                "temperature_alerts": True,
                "storm_alerts": True
            }
        
        return context


async def main():
    """Main function"""
    tester = WeatherWatcherAgentTester()
    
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
