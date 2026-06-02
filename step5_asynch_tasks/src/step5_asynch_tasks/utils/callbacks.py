"""
Custom callbacks for CrewAI task monitoring.
Prints task completion details including the thread name so you can
see async tasks running on different threads.
"""

from crewai.tasks.task_output import TaskOutput
from datetime import datetime
import json
import threading

def create_task_callback(task_name: str):
    """
    Factory function to create task-specific callbacks.
    
    Args:
        task_name (str): Name of the task for display purposes
        
    Returns:
        function: Callback function for the specified task
    """
    def task_callback(output: TaskOutput):
        log_entry = {
            "thread_name": threading.current_thread().name,
            "timestamp": datetime.now().isoformat(),
            "task_name": task_name,
            "task_description": output.description,
            "status": "completed",
            "output_summary": output.raw[:200] + "..." if len(output.raw) > 200 else output.raw
        }
        
        print(f"✅ Task Completion Log: {json.dumps(log_entry, indent=2)}")
        print(f"🎯 {task_name} completed on thread: {threading.current_thread().name}")
        
    return task_callback