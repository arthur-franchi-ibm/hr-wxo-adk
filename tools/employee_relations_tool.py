"""
HR-WXO-ADK - Employee Relations Case Management Tool

This tool manages employee relations cases including Performance Improvement Plans (PIPs),
Grievances, Investigations, and Disciplinary Actions. It tracks case status, assigned HR
representatives, and identifies cases requiring immediate attention.

All cases are handled with appropriate confidentiality levels and compliance with
employment law and company policies.
"""

from ibm_watsonx_orchestrate.agent_builder.tools import tool
from typing import Optional
from datetime import datetime, timedelta


@tool(description="Check employee relations cases and identify action items requiring HR attention.")
def check_employee_cases(employee_id: Optional[str] = None, case_type: Optional[str] = None) -> list:
    """
    Retrieves employee relations cases with status tracking and action requirements.

    Parameters:
    - employee_id: Optional employee ID to filter (format: EMP-YYYY-NNNN)
    - case_type: Optional case type filter (PIP/Grievance/Investigation/Disciplinary Action)

    Returns:
    - A list of dictionaries with keys:
        - 'employee_id': Employee identifier
        - 'employee_name': Full name of employee
        - 'active_cases': List of active ER cases including:
            - 'case_id': Case identifier
            - 'case_type': Type of case
            - 'opened_date': Date case was opened
            - 'status': Current status (Active/Under Review/Closed)
            - 'assigned_to': HR representative handling case
            - 'next_review_date': Next scheduled review
            - 'priority': Priority level (High/Medium/Low)
            - 'confidential': Confidentiality flag
        - 'performance_reviews': Recent performance review data
        - 'action_required': Flag indicating if immediate action needed
    """
    try:
        # Current date for calculations
        today = datetime(2025, 5, 17)
        
        # Employee relations cases - 7 active cases across different types
        employee_cases_data = [
            {
                "employee_id": "EMP-2025-4521",
                "employee_name": "Robert Mitchell",
                "department": "Sales",
                "active_cases": [
                    {
                        "case_id": "ER-2025-042",
                        "case_type": "PIP",
                        "opened_date": (today - timedelta(days=45)).strftime("%Y-%m-%d"),
                        "status": "Active",
                        "assigned_to": "Emily Rodriguez - HR Business Partner",
                        "next_review_date": (today + timedelta(days=15)).strftime("%Y-%m-%d"),
                        "priority": "High",
                        "confidential": True,
                        "description": "Performance Improvement Plan - Sales targets not met for 3 consecutive quarters",
                        "milestones": [
                            {"milestone": "Initial meeting completed", "completed": True},
                            {"milestone": "30-day review", "completed": True},
                            {"milestone": "60-day review", "completed": False},
                            {"milestone": "Final evaluation", "completed": False}
                        ]
                    }
                ],
                "performance_reviews": [
                    {"review_date": "2024-12-15", "rating": "Needs Improvement", "reviewer": "Sarah Johnson"}
                ]
            },
            {
                "employee_id": "EMP-2025-3892",
                "employee_name": "Jennifer Adams",
                "department": "Engineering",
                "active_cases": [
                    {
                        "case_id": "ER-2025-038",
                        "case_type": "Grievance",
                        "opened_date": (today - timedelta(days=22)).strftime("%Y-%m-%d"),
                        "status": "Under Review",
                        "assigned_to": "Michael Chen - HR Director",
                        "next_review_date": (today + timedelta(days=5)).strftime("%Y-%m-%d"),
                        "priority": "High",
                        "confidential": True,
                        "description": "Formal grievance regarding team assignment and project allocation",
                        "milestones": [
                            {"milestone": "Grievance filed", "completed": True},
                            {"milestone": "Initial investigation", "completed": True},
                            {"milestone": "Mediation scheduled", "completed": False},
                            {"milestone": "Resolution", "completed": False}
                        ]
                    }
                ],
                "performance_reviews": [
                    {"review_date": "2025-01-20", "rating": "Meets Expectations", "reviewer": "David Kim"}
                ]
            },
            {
                "employee_id": "EMP-2025-4103",
                "employee_name": "Thomas Bradley",
                "department": "Operations",
                "active_cases": [
                    {
                        "case_id": "ER-2025-051",
                        "case_type": "Investigation",
                        "opened_date": (today - timedelta(days=12)).strftime("%Y-%m-%d"),
                        "status": "Active",
                        "assigned_to": "Lisa Anderson - HR Compliance Manager",
                        "next_review_date": (today + timedelta(days=3)).strftime("%Y-%m-%d"),
                        "priority": "High",
                        "confidential": True,
                        "description": "Investigation into workplace conduct allegations",
                        "milestones": [
                            {"milestone": "Complaint received", "completed": True},
                            {"milestone": "Witness interviews", "completed": True},
                            {"milestone": "Evidence review", "completed": False},
                            {"milestone": "Final report", "completed": False}
                        ]
                    }
                ],
                "performance_reviews": [
                    {"review_date": "2025-02-10", "rating": "Meets Expectations", "reviewer": "Amanda Foster"}
                ]
            },
            {
                "employee_id": "EMP-2025-3654",
                "employee_name": "Patricia Collins",
                "department": "Customer Success",
                "active_cases": [
                    {
                        "case_id": "ER-2025-047",
                        "case_type": "Disciplinary Action",
                        "opened_date": (today - timedelta(days=8)).strftime("%Y-%m-%d"),
                        "status": "Active",
                        "assigned_to": "Emily Rodriguez - HR Business Partner",
                        "next_review_date": (today + timedelta(days=7)).strftime("%Y-%m-%d"),
                        "priority": "Medium",
                        "confidential": True,
                        "description": "Written warning for attendance policy violations",
                        "milestones": [
                            {"milestone": "Verbal warning issued", "completed": True},
                            {"milestone": "Written warning issued", "completed": True},
                            {"milestone": "Follow-up meeting", "completed": False},
                            {"milestone": "Improvement verification", "completed": False}
                        ]
                    }
                ],
                "performance_reviews": [
                    {"review_date": "2025-03-05", "rating": "Meets Expectations", "reviewer": "William Brown"}
                ]
            },
            {
                "employee_id": "EMP-2025-4287",
                "employee_name": "Daniel Foster",
                "department": "Marketing",
                "active_cases": [
                    {
                        "case_id": "ER-2025-049",
                        "case_type": "PIP",
                        "opened_date": (today - timedelta(days=30)).strftime("%Y-%m-%d"),
                        "status": "Active",
                        "assigned_to": "Michael Chen - HR Director",
                        "next_review_date": (today + timedelta(days=30)).strftime("%Y-%m-%d"),
                        "priority": "Medium",
                        "confidential": True,
                        "description": "Performance Improvement Plan - Quality of work and deadline adherence",
                        "milestones": [
                            {"milestone": "Initial meeting completed", "completed": True},
                            {"milestone": "30-day review", "completed": False},
                            {"milestone": "60-day review", "completed": False},
                            {"milestone": "Final evaluation", "completed": False}
                        ]
                    }
                ],
                "performance_reviews": [
                    {"review_date": "2025-01-15", "rating": "Needs Improvement", "reviewer": "Sophia Chen"}
                ]
            },
            {
                "employee_id": "EMP-2025-3921",
                "employee_name": "Michelle Turner",
                "department": "Finance",
                "active_cases": [
                    {
                        "case_id": "ER-2025-053",
                        "case_type": "Grievance",
                        "opened_date": (today - timedelta(days=18)).strftime("%Y-%m-%d"),
                        "status": "Under Review",
                        "assigned_to": "Lisa Anderson - HR Compliance Manager",
                        "next_review_date": (today + timedelta(days=10)).strftime("%Y-%m-%d"),
                        "priority": "Medium",
                        "confidential": True,
                        "description": "Grievance regarding compensation and promotion decisions",
                        "milestones": [
                            {"milestone": "Grievance filed", "completed": True},
                            {"milestone": "Initial investigation", "completed": True},
                            {"milestone": "Compensation review", "completed": False},
                            {"milestone": "Resolution", "completed": False}
                        ]
                    }
                ],
                "performance_reviews": [
                    {"review_date": "2025-02-28", "rating": "Exceeds Expectations", "reviewer": "David Thompson"}
                ]
            },
            {
                "employee_id": "EMP-2025-4512",
                "employee_name": "Christopher Hayes",
                "department": "Product",
                "active_cases": [
                    {
                        "case_id": "ER-2025-055",
                        "case_type": "Investigation",
                        "opened_date": (today - timedelta(days=5)).strftime("%Y-%m-%d"),
                        "status": "Active",
                        "assigned_to": "Emily Rodriguez - HR Business Partner",
                        "next_review_date": (today + timedelta(days=2)).strftime("%Y-%m-%d"),
                        "priority": "High",
                        "confidential": True,
                        "description": "Investigation into data security policy compliance",
                        "milestones": [
                            {"milestone": "Incident reported", "completed": True},
                            {"milestone": "Initial assessment", "completed": True},
                            {"milestone": "IT forensics review", "completed": False},
                            {"milestone": "Final determination", "completed": False}
                        ]
                    }
                ],
                "performance_reviews": [
                    {"review_date": "2025-03-20", "rating": "Meets Expectations", "reviewer": "James Wilson"}
                ]
            },
        ]
        
        # Process and filter cases
        results = []
        for emp_data in employee_cases_data:
            # Apply employee_id filter if provided
            if employee_id and emp_data["employee_id"] != employee_id:
                continue
            
            # Apply case_type filter if provided
            if case_type:
                filtered_cases = [
                    case for case in emp_data["active_cases"]
                    if case["case_type"].upper() == case_type.upper()
                ]
                if not filtered_cases:
                    continue
                emp_data["active_cases"] = filtered_cases
            
            # Determine if action is required (next review within 7 days or high priority)
            action_required = False
            for case in emp_data["active_cases"]:
                next_review = datetime.strptime(case["next_review_date"], "%Y-%m-%d")
                days_until_review = (next_review - today).days
                if days_until_review <= 7 or case["priority"] == "High":
                    action_required = True
                    break
            
            # Build result record
            record = {
                "employee_id": emp_data["employee_id"],
                "employee_name": emp_data["employee_name"],
                "department": emp_data["department"],
                "active_cases": emp_data["active_cases"],
                "total_active_cases": len(emp_data["active_cases"]),
                "performance_reviews": emp_data["performance_reviews"],
                "action_required": action_required
            }
            
            results.append(record)
        
        if not results:
            if employee_id:
                return [{"message": f"No active cases found for employee {employee_id}"}]
            elif case_type:
                return [{"message": f"No active cases found for case type {case_type}"}]
            else:
                return [{"message": "No active employee relations cases found"}]
        
        return results
        
    except Exception as e:
        return [{"error": f"Employee relations case check failed: {str(e)}"}]

# Made with Bob