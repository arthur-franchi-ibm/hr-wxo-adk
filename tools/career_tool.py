"""
HR-WXO-ADK - Career Development and Training Recommendations Tool

This tool provides personalized training recommendations based on employee's current role,
target role, and identified skill gaps. It helps employees plan their career progression
by suggesting relevant training programs with priority levels.

Training categories include: Technical Skills, Leadership, Soft Skills, Certifications,
and Industry-Specific knowledge.
"""

from ibm_watsonx_orchestrate.agent_builder.tools import tool
from typing import Optional
from datetime import datetime, timedelta


@tool(description="Get personalized training recommendations based on career goals and skill gaps.")
def get_training_recommendations(employee_id: str, target_role: Optional[str] = None) -> list:
    """
    Retrieves training recommendations for an employee based on career path and skill gaps.

    Parameters:
    - employee_id: Employee ID (required, format: EMP-YYYY-NNNN)
    - target_role: Optional target role to filter recommendations

    Returns:
    - A list of dictionaries with keys:
        - 'employee_id': Employee identifier
        - 'employee_name': Full name of employee
        - 'current_role': Current job title
        - 'career_path': Defined career progression path
        - 'next_target_role': Next role in career path
        - 'skill_gaps': List of skills needing development with gap scores
        - 'recommended_trainings': List of training programs including:
            - 'training_id': Training identifier
            - 'training_name': Name of training program
            - 'provider': Training provider/platform
            - 'duration_hours': Duration in hours
            - 'cost': Cost in USD
            - 'priority': Priority level (High/Medium/Low)
            - 'estimated_completion': Estimated completion date
    """
    try:
        # Current date for calculations
        today = datetime(2025, 5, 17)
        
        # Training catalog - 12 available trainings
        training_catalog = [
            {
                "training_id": "TRN-TECH-101",
                "training_name": "Advanced Python Programming",
                "provider": "Coursera",
                "category": "Technical",
                "duration_hours": 40,
                "cost": 299.00,
                "skills_addressed": ["Python", "Programming", "Data Structures"]
            },
            {
                "training_id": "TRN-TECH-102",
                "training_name": "Cloud Architecture - AWS Solutions Architect",
                "provider": "AWS Training",
                "category": "Technical",
                "duration_hours": 60,
                "cost": 499.00,
                "skills_addressed": ["Cloud Computing", "AWS", "Architecture"]
            },
            {
                "training_id": "TRN-LEAD-201",
                "training_name": "Leadership Fundamentals",
                "provider": "LinkedIn Learning",
                "category": "Leadership",
                "duration_hours": 20,
                "cost": 199.00,
                "skills_addressed": ["Leadership", "Team Management", "Communication"]
            },
            {
                "training_id": "TRN-LEAD-202",
                "training_name": "Strategic Leadership and Management",
                "provider": "Harvard Business School Online",
                "category": "Leadership",
                "duration_hours": 80,
                "cost": 1500.00,
                "skills_addressed": ["Strategic Thinking", "Leadership", "Business Strategy"]
            },
            {
                "training_id": "TRN-SOFT-301",
                "training_name": "Effective Communication Skills",
                "provider": "Udemy",
                "category": "Soft Skills",
                "duration_hours": 15,
                "cost": 89.00,
                "skills_addressed": ["Communication", "Presentation", "Interpersonal Skills"]
            },
            {
                "training_id": "TRN-SOFT-302",
                "training_name": "Project Management Essentials",
                "provider": "PMI",
                "category": "Soft Skills",
                "duration_hours": 35,
                "cost": 399.00,
                "skills_addressed": ["Project Management", "Planning", "Execution"]
            },
            {
                "training_id": "TRN-CERT-401",
                "training_name": "PMP Certification Prep",
                "provider": "PMI",
                "category": "Certification",
                "duration_hours": 100,
                "cost": 1200.00,
                "skills_addressed": ["Project Management", "PMP", "Certification"]
            },
            {
                "training_id": "TRN-CERT-402",
                "training_name": "AWS Certified Solutions Architect",
                "provider": "AWS Training",
                "category": "Certification",
                "duration_hours": 80,
                "cost": 899.00,
                "skills_addressed": ["AWS", "Cloud Computing", "Certification"]
            },
            {
                "training_id": "TRN-TECH-103",
                "training_name": "Data Analytics with Python and Pandas",
                "provider": "DataCamp",
                "category": "Technical",
                "duration_hours": 30,
                "cost": 249.00,
                "skills_addressed": ["Data Analysis", "Python", "Analytics"]
            },
            {
                "training_id": "TRN-TECH-104",
                "training_name": "Machine Learning Fundamentals",
                "provider": "Coursera",
                "category": "Technical",
                "duration_hours": 50,
                "cost": 399.00,
                "skills_addressed": ["Machine Learning", "AI", "Data Science"]
            },
            {
                "training_id": "TRN-SOFT-303",
                "training_name": "Agile and Scrum Methodology",
                "provider": "Scrum Alliance",
                "category": "Soft Skills",
                "duration_hours": 25,
                "cost": 299.00,
                "skills_addressed": ["Agile", "Scrum", "Project Management"]
            },
            {
                "training_id": "TRN-LEAD-203",
                "training_name": "Executive Leadership Program",
                "provider": "MIT Sloan",
                "category": "Leadership",
                "duration_hours": 120,
                "cost": 3500.00,
                "skills_addressed": ["Executive Leadership", "Strategy", "Innovation"]
            },
        ]
        
        # Employee career development data
        employees_career_data = {
            "EMP-2025-5678": {
                "employee_name": "Alexandra Martinez",
                "current_role": "Senior Software Engineer",
                "career_path": "Technical Leadership Track",
                "next_target_role": "Engineering Manager",
                "skill_gaps": [
                    {"skill": "Team Management", "gap_score": 2.5},
                    {"skill": "Leadership", "gap_score": 2.0},
                    {"skill": "Strategic Thinking", "gap_score": 1.5},
                    {"skill": "Communication", "gap_score": 1.0}
                ]
            },
            "EMP-2025-5679": {
                "employee_name": "Marcus Johnson",
                "current_role": "Sales Representative",
                "career_path": "Sales Leadership Track",
                "next_target_role": "Sales Manager",
                "skill_gaps": [
                    {"skill": "Leadership", "gap_score": 2.5},
                    {"skill": "Strategic Thinking", "gap_score": 2.0},
                    {"skill": "Team Management", "gap_score": 2.0},
                    {"skill": "Business Strategy", "gap_score": 1.5}
                ]
            },
            "EMP-2025-5680": {
                "employee_name": "Sophia Chen",
                "current_role": "Marketing Specialist",
                "career_path": "Marketing Management Track",
                "next_target_role": "Marketing Manager",
                "skill_gaps": [
                    {"skill": "Data Analysis", "gap_score": 2.0},
                    {"skill": "Leadership", "gap_score": 1.5},
                    {"skill": "Project Management", "gap_score": 1.5},
                    {"skill": "Strategic Thinking", "gap_score": 1.0}
                ]
            },
            "EMP-2025-5681": {
                "employee_name": "David Thompson",
                "current_role": "Financial Analyst",
                "career_path": "Finance Leadership Track",
                "next_target_role": "Senior Financial Analyst",
                "skill_gaps": [
                    {"skill": "Data Analysis", "gap_score": 1.5},
                    {"skill": "Python", "gap_score": 2.0},
                    {"skill": "Communication", "gap_score": 1.0},
                    {"skill": "Presentation", "gap_score": 1.0}
                ]
            },
            "EMP-2025-5682": {
                "employee_name": "Emily Rodriguez",
                "current_role": "HR Coordinator",
                "career_path": "HR Management Track",
                "next_target_role": "HR Business Partner",
                "skill_gaps": [
                    {"skill": "Strategic Thinking", "gap_score": 2.0},
                    {"skill": "Business Strategy", "gap_score": 1.5},
                    {"skill": "Leadership", "gap_score": 1.5},
                    {"skill": "Communication", "gap_score": 0.5}
                ]
            },
        }
        
        # Check if employee exists
        if employee_id not in employees_career_data:
            return [{"error": f"Employee {employee_id} not found in career development system"}]
        
        employee = employees_career_data[employee_id]
        
        # If target role specified, check if it matches
        if target_role and employee["next_target_role"] != target_role:
            return [{"error": f"Target role '{target_role}' does not match employee's career path. Current target: {employee['next_target_role']}"}]
        
        # Match trainings to skill gaps
        recommended_trainings = []
        for training in training_catalog:
            # Check if training addresses any skill gaps
            matching_skills = []
            max_gap_score = 0
            
            for skill_gap in employee["skill_gaps"]:
                for training_skill in training["skills_addressed"]:
                    if training_skill.lower() in skill_gap["skill"].lower() or skill_gap["skill"].lower() in training_skill.lower():
                        matching_skills.append(skill_gap["skill"])
                        max_gap_score = max(max_gap_score, skill_gap["gap_score"])
            
            if matching_skills:
                # Determine priority based on gap score
                if max_gap_score >= 2.0:
                    priority = "High"
                    completion_days = 30
                elif max_gap_score >= 1.0:
                    priority = "Medium"
                    completion_days = 60
                else:
                    priority = "Low"
                    completion_days = 90
                
                estimated_completion = (today + timedelta(days=completion_days)).strftime("%Y-%m-%d")
                
                recommended_trainings.append({
                    "training_id": training["training_id"],
                    "training_name": training["training_name"],
                    "provider": training["provider"],
                    "duration_hours": training["duration_hours"],
                    "cost": training["cost"],
                    "priority": priority,
                    "estimated_completion": estimated_completion,
                    "addresses_skills": matching_skills
                })
        
        # Sort by priority (High > Medium > Low)
        priority_order = {"High": 0, "Medium": 1, "Low": 2}
        recommended_trainings.sort(key=lambda x: priority_order[x["priority"]])
        
        # Build result
        result = {
            "employee_id": employee_id,
            "employee_name": employee["employee_name"],
            "current_role": employee["current_role"],
            "career_path": employee["career_path"],
            "next_target_role": employee["next_target_role"],
            "skill_gaps": employee["skill_gaps"],
            "recommended_trainings": recommended_trainings,
            "total_training_cost": sum(t["cost"] for t in recommended_trainings),
            "total_training_hours": sum(t["duration_hours"] for t in recommended_trainings)
        }
        
        return [result]
        
    except Exception as e:
        return [{"error": f"Training recommendations retrieval failed: {str(e)}"}]

# Made with Bob