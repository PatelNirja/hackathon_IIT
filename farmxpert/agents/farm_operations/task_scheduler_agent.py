from typing import Dict, Any, List
from datetime import datetime, timedelta
from core.base_agent.base_agent import BaseAgent
from services.gemini_service import gemini_service
from repositories.farm_repository import FarmRepository
from sqlalchemy.orm import Session

class TaskSchedulerAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Task Scheduler Agent",
            description="Creates and manages farm task schedules based on crops, weather, and farm operations"
        )
    
    async def handle(self, query: str, context: Dict[str, Any] = None, db: Session = None) -> Dict[str, Any]:
        """Handle task scheduling requests"""
        try:
            if not db:
                return {"error": "Database session required"}
            
            farm_repo = FarmRepository(db)
            farm_id = context.get('farm_id') if context else None
            
            if not farm_id:
                return {"error": "Farm ID required for task scheduling"}
            
            # Get farm data
            farm = farm_repo.get_farm(farm_id)
            active_crops = farm_repo.get_active_crops(farm_id)
            current_tasks = farm_repo.get_farm_tasks(farm_id, status="pending")
            
            # Use Gemini to optimize operations
            farm_data = {
                'size': farm.size_acres if farm else 0,
                'crops': [crop.crop_type for crop in active_crops],
                'current_tasks': len(current_tasks)
            }
            
            optimization_result = await gemini_service.optimize_farm_operations(farm_data)
            
            # Generate basic task schedule
            task_schedule = self._generate_basic_schedule(farm_id, active_crops)
            
            # Create tasks in database
            created_tasks = []
            for task_data in task_schedule[:10]:  # Limit to 10 tasks
                try:
                    task = farm_repo.create_task(task_data)
                    created_tasks.append({
                        'id': task.id,
                        'title': task.title,
                        'scheduled_date': task.scheduled_date.isoformat() if task.scheduled_date else None
                    })
                except Exception as e:
                    self.logger.error(f"Failed to create task: {e}")
            
            return {
                "agent_name": self.name,
                "optimization_result": optimization_result,
                "tasks_created": len(created_tasks),
                "schedule": created_tasks
            }
            
        except Exception as e:
            self.logger.error(f"Error in task scheduling: {e}")
            return {"error": f"Failed to schedule tasks: {str(e)}"}
    
    def _generate_basic_schedule(self, farm_id: int, active_crops: List) -> List[Dict[str, Any]]:
        """Generate basic task schedule"""
        tasks = []
        current_date = datetime.now()
        
        # Add weekly maintenance
        for i in range(4):
            task_date = current_date + timedelta(days=i*7)
            tasks.append({
                'farm_id': farm_id,
                'task_type': 'maintenance',
                'title': 'Weekly Farm Maintenance',
                'description': 'General farm maintenance and equipment check',
                'scheduled_date': task_date,
                'priority': 'medium',
                'status': 'pending'
            })
        
        # Add crop-specific tasks
        for crop in active_crops:
            if crop.planting_date:
                days_since_planting = (current_date - crop.planting_date).days
                
                if days_since_planting < 30:
                    tasks.append({
                        'farm_id': farm_id,
                        'crop_id': crop.id,
                        'task_type': 'irrigation',
                        'title': f'Irrigate {crop.crop_type}',
                        'description': 'Regular irrigation cycle',
                        'scheduled_date': current_date + timedelta(days=3),
                        'priority': 'medium',
                        'status': 'pending'
                    })
        
        return tasks
