"""
HR-WXO-ADK - Employee Onboarding Management Tool

This tool manages the onboarding process for new hires, tracking completion of
mandatory tasks and documentation. It identifies employees requiring follow-up
based on completion percentage and proximity to start date.

The tool includes essential onboarding tasks: I-9 Form, W-4 Form, Benefits Enrollment,
Direct Deposit Setup, IT Equipment, Background Check, and Drug Test.
"""

from ibm_watsonx_orchestrate.agent_builder.tools import tool
from typing import Optional
from datetime import datetime, timedelta


@tool(description="Check onboarding status for new hires and identify employees requiring follow-up.")
def check_onboarding_status(employee_id: Optional[str] = None) -> list:
    """
    Retrieves onboarding status for new employees with task completion tracking.

    Parameters:
    - employee_id: Optional employee ID to filter (format: EMP-YYYY-NNNN)

    Returns:
    - A list of dictionaries with keys:
        - 'employee_id': Employee identifier
        - 'employee_name': Full name of employee
        - 'hire_date': Date employee was hired
        - 'start_date': Official start date
        - 'department': Department assignment
        - 'onboarding_tasks': List of tasks with completion status
        - 'completion_percentage': Overall completion percentage
        - 'days_until_start': Days remaining until start date
        - 'action': Status flag (Delayed/Follow-up Required/On Track)
    """
    try:
        # Current date for calculations
        today = datetime(2025, 5, 17)
        
        # New employees in onboarding process - 8 employees
        onboarding_data = [
            {
                "employee_id": "EMP-2025-5678",
                "employee_name": "Alexandra Martinez",
                "hire_date": "2025-05-10",
                "start_date": today + timedelta(days=5),
                "department": "Engineering",
                "onboarding_tasks": [
                    {"task": "I-9 Form", "completed": True, "completed_date": "2025-05-11"},
                    {"task": "W-4 Form", "completed": True, "completed_date": "2025-05-11"},
                    {"task": "Benefits Enrollment", "completed": True, "completed_date": "2025-05-12"},
                    {"task": "Direct Deposit Setup", "completed": True, "completed_date": "2025-05-12"},
                    {"task": "IT Equipment", "completed": False, "completed_date": None},
                    {"task": "Background Check", "completed": True, "completed_date": "2025-05-08"},
                    {"task": "Drug Test", "completed": True, "completed_date": "2025-05-09"},
                ]
            },
            {
                "employee_id": "EMP-2025-5679",
                "employee_name": "Marcus Johnson",
                "hire_date": "2025-05-08",
                "start_date": today + timedelta(days=3),
                "department": "Sales",
                "onboarding_tasks": [
                    {"task": "I-9 Form", "completed": True, "completed_date": "2025-05-09"},
                    {"task": "W-4 Form", "completed": True, "completed_date": "2025-05-09"},
                    {"task": "Benefits Enrollment", "completed": False, "completed_date": None},
                    {"task": "Direct Deposit Setup", "completed": True, "completed_date": "2025-05-10"},
                    {"task": "IT Equipment", "completed": False, "completed_date": None},
                    {"task": "Background Check", "completed": True, "completed_date": "2025-05-06"},
                    {"task": "Drug Test", "completed": True, "completed_date": "2025-05-07"},
                ]
            },
            {
                "employee_id": "EMP-2025-5680",
                "employee_name": "Sophia Chen",
                "hire_date": "2025-05-12",
                "start_date": today + timedelta(days=10),
                "department": "Marketing",
                "onboarding_tasks": [
                    {"task": "I-9 Form", "completed": True, "completed_date": "2025-05-13"},
                    {"task": "W-4 Form", "completed": True, "completed_date": "2025-05-13"},
                    {"task": "Benefits Enrollment", "completed": True, "completed_date": "2025-05-14"},
                    {"task": "Direct Deposit Setup", "completed": True, "completed_date": "2025-05-14"},
                    {"task": "IT Equipment", "completed": True, "completed_date": "2025-05-15"},
                    {"task": "Background Check", "completed": True, "completed_date": "2025-05-10"},
                    {"task": "Drug Test", "completed": True, "completed_date": "2025-05-11"},
                ]
            },
            {
                "employee_id": "EMP-2025-5681",
                "employee_name": "David Thompson",
                "hire_date": "2025-05-05",
                "start_date": today + timedelta(days=1),
                "department": "Finance",
                "onboarding_tasks": [
                    {"task": "I-9 Form", "completed": True, "completed_date": "2025-05-06"},
                    {"task": "W-4 Form", "completed": True, "completed_date": "2025-05-06"},
                    {"task": "Benefits Enrollment", "completed": False, "completed_date": None},
                    {"task": "Direct Deposit Setup", "completed": False, "completed_date": None},
                    {"task": "IT Equipment", "completed": False, "completed_date": None},
                    {"task": "Background Check", "completed": True, "completed_date": "2025-05-03"},
                    {"task": "Drug Test", "completed": True, "completed_date": "2025-05-04"},
                ]
            },
            {
                "employee_id": "EMP-2025-5682",
                "employee_name": "Emily Rodriguez",
                "hire_date": "2025-05-14",
                "start_date": today + timedelta(days=14),
                "department": "Human Resources",
                "onboarding_tasks": [
                    {"task": "I-9 Form", "completed": True, "completed_date": "2025-05-15"},
                    {"task": "W-4 Form", "completed": True, "completed_date": "2025-05-15"},
                    {"task": "Benefits Enrollment", "completed": True, "completed_date": "2025-05-16"},
                    {"task": "Direct Deposit Setup", "completed": True, "completed_date": "2025-05-16"},
                    {"task": "IT Equipment", "completed": False, "completed_date": None},
                    {"task": "Background Check", "completed": True, "completed_date": "2025-05-12"},
                    {"task": "Drug Test", "completed": True, "completed_date": "2025-05-13"},
                ]
            },
            {
                "employee_id": "EMP-2025-5683",
                "employee_name": "James Wilson",
                "hire_date": "2025-05-09",
                "start_date": today + timedelta(days=7),
                "department": "Product",
                "onboarding_tasks": [
                    {"task": "I-9 Form", "completed": True, "completed_date": "2025-05-10"},
                    {"task": "W-4 Form", "completed": True, "completed_date": "2025-05-10"},
                    {"task": "Benefits Enrollment", "completed": True, "completed_date": "2025-05-11"},
                    {"task": "Direct Deposit Setup", "completed": True, "completed_date": "2025-05-11"},
                    {"task": "IT Equipment", "completed": True, "completed_date": "2025-05-13"},
                    {"task": "Background Check", "completed": True, "completed_date": "2025-05-07"},
                    {"task": "Drug Test", "completed": False, "completed_date": None},
                ]
            },
            {
                "employee_id": "EMP-2025-5684",
                "employee_name": "Olivia Anderson",
                "hire_date": "2025-05-11",
                "start_date": today + timedelta(days=8),
                "department": "Design",
                "onboarding_tasks": [
                    {"task": "I-9 Form", "completed": True, "completed_date": "2025-05-12"},
                    {"task": "W-4 Form", "completed": True, "completed_date": "2025-05-12"},
                    {"task": "Benefits Enrollment", "completed": True, "completed_date": "2025-05-13"},
                    {"task": "Direct Deposit Setup", "completed": True, "completed_date": "2025-05-13"},
                    {"task": "IT Equipment", "completed": True, "completed_date": "2025-05-14"},
                    {"task": "Background Check", "completed": True, "completed_date": "2025-05-09"},
                    {"task": "Drug Test", "completed": True, "completed_date": "2025-05-10"},
                ]
            },
            {
                "employee_id": "EMP-2025-5685",
                "employee_name": "William Brown",
                "hire_date": "2025-05-13",
                "start_date": today + timedelta(days=12),
                "department": "Customer Success",
                "onboarding_tasks": [
                    {"task": "I-9 Form", "completed": True, "completed_date": "2025-05-14"},
                    {"task": "W-4 Form", "completed": False, "completed_date": None},
                    {"task": "Benefits Enrollment", "completed": False, "completed_date": None},
                    {"task": "Direct Deposit Setup", "completed": True, "completed_date": "2025-05-15"},
                    {"task": "IT Equipment", "completed": False, "completed_date": None},
                    {"task": "Background Check", "completed": True, "completed_date": "2025-05-11"},
                    {"task": "Drug Test", "completed": True, "completed_date": "2025-05-12"},
                ]
            },
        ]
        
        # Process each employee
        results = []
        for emp in onboarding_data:
            # Calculate completion percentage
            total_tasks = len(emp["onboarding_tasks"])
            completed_tasks = sum(1 for task in emp["onboarding_tasks"] if task["completed"])
            completion_percentage = round((completed_tasks / total_tasks) * 100, 1)
            
            # Calculate days until start
            days_until_start = (emp["start_date"] - today).days
            
            # Determine action based on completion and days until start
            if completion_percentage < 50 and days_until_start < 7:
                action = "Delayed"
            elif completion_percentage < 80:
                action = "Follow-up Required"
            else:
                action = "On Track"
            
            # Build result record
            record = {
                "employee_id": emp["employee_id"],
                "employee_name": emp["employee_name"],
                "hire_date": emp["hire_date"],
                "start_date": emp["start_date"].strftime("%Y-%m-%d"),
                "department": emp["department"],
                "onboarding_tasks": emp["onboarding_tasks"],
                "completion_percentage": completion_percentage,
                "days_until_start": days_until_start,
                "action": action
            }
            
            # Apply filter if provided
            if employee_id and emp["employee_id"] != employee_id:
                continue
                
            results.append(record)
        
        return results
        
    except Exception as e:
        return [{"error": f"Onboarding status check failed: {str(e)}"}]

# Made with Bob