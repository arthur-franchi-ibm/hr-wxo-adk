"""
HR-WXO-ADK - Benefits Eligibility Verification Tool

This tool verifies employee eligibility for various benefit programs including
Health Insurance, Retirement Plans (401k), Life Insurance, and Wellness Programs.
It tracks enrollment status and calculates cost sharing between employee and employer.

Benefits eligibility is typically based on employment type (Full-Time vs Part-Time)
and tenure (waiting period from hire date).
"""

from ibm_watsonx_orchestrate.agent_builder.tools import tool
from typing import Optional
from datetime import datetime, timedelta


@tool(description="Verify employee benefits eligibility and enrollment status across all benefit categories.")
def verify_benefits_eligibility(employee_id: str, benefit_category: Optional[str] = None) -> list:
    """
    Verifies benefits eligibility for an employee and returns enrollment details.

    Parameters:
    - employee_id: Employee ID (required, format: EMP-YYYY-NNNN)
    - benefit_category: Optional filter by category (Health/Retirement/Insurance/Wellness)

    Returns:
    - A list of dictionaries with keys:
        - 'employee_id': Employee identifier
        - 'employee_name': Full name of employee
        - 'employment_type': Full-Time or Part-Time
        - 'hire_date': Date of hire
        - 'benefits_eligible_date': Date when benefits become available
        - 'benefits': List of benefit details including:
            - 'benefit_id': Benefit identifier
            - 'benefit_name': Name of benefit
            - 'category': Benefit category
            - 'eligible': Eligibility status (Yes/No)
            - 'enrolled': Enrollment status (Yes/No)
            - 'monthly_cost_employee': Employee monthly contribution
            - 'monthly_cost_employer': Employer monthly contribution
            - 'status': Overall status (Active/Pending/Not Eligible)
    """
    try:
        # Current date for calculations
        today = datetime(2025, 5, 17)
        
        # Employee benefits data - 15 benefits across 4 categories
        # Standard eligibility: Full-Time employees after 30 days
        benefits_catalog = [
            # Health Insurance (4 plans)
            {
                "benefit_id": "BEN-HEALTH-001",
                "benefit_name": "Medical Insurance - PPO Plan",
                "category": "Health",
                "eligibility_days": 30,
                "monthly_cost_employee": 250.00,
                "monthly_cost_employer": 450.00,
                "employment_types": ["Full-Time"]
            },
            {
                "benefit_id": "BEN-HEALTH-002",
                "benefit_name": "Medical Insurance - HMO Plan",
                "category": "Health",
                "eligibility_days": 30,
                "monthly_cost_employee": 180.00,
                "monthly_cost_employer": 380.00,
                "employment_types": ["Full-Time"]
            },
            {
                "benefit_id": "BEN-HEALTH-003",
                "benefit_name": "Dental Insurance",
                "category": "Health",
                "eligibility_days": 30,
                "monthly_cost_employee": 35.00,
                "monthly_cost_employer": 45.00,
                "employment_types": ["Full-Time"]
            },
            {
                "benefit_id": "BEN-HEALTH-004",
                "benefit_name": "Vision Insurance",
                "category": "Health",
                "eligibility_days": 30,
                "monthly_cost_employee": 15.00,
                "monthly_cost_employer": 20.00,
                "employment_types": ["Full-Time"]
            },
            # Retirement (3 plans)
            {
                "benefit_id": "BEN-RETIRE-001",
                "benefit_name": "401(k) Plan - Standard",
                "category": "Retirement",
                "eligibility_days": 90,
                "monthly_cost_employee": 300.00,
                "monthly_cost_employer": 150.00,  # 50% match up to 6%
                "employment_types": ["Full-Time"]
            },
            {
                "benefit_id": "BEN-RETIRE-002",
                "benefit_name": "401(k) Plan - Roth",
                "category": "Retirement",
                "eligibility_days": 90,
                "monthly_cost_employee": 300.00,
                "monthly_cost_employer": 150.00,
                "employment_types": ["Full-Time"]
            },
            {
                "benefit_id": "BEN-RETIRE-003",
                "benefit_name": "Employee Stock Purchase Plan",
                "category": "Retirement",
                "eligibility_days": 180,
                "monthly_cost_employee": 200.00,
                "monthly_cost_employer": 0.00,  # 15% discount on stock
                "employment_types": ["Full-Time"]
            },
            # Insurance (5 plans)
            {
                "benefit_id": "BEN-INSURE-001",
                "benefit_name": "Life Insurance - Basic",
                "category": "Insurance",
                "eligibility_days": 1,
                "monthly_cost_employee": 0.00,
                "monthly_cost_employer": 25.00,
                "employment_types": ["Full-Time"]
            },
            {
                "benefit_id": "BEN-INSURE-002",
                "benefit_name": "Life Insurance - Supplemental",
                "category": "Insurance",
                "eligibility_days": 30,
                "monthly_cost_employee": 40.00,
                "monthly_cost_employer": 0.00,
                "employment_types": ["Full-Time"]
            },
            {
                "benefit_id": "BEN-INSURE-003",
                "benefit_name": "Short-Term Disability",
                "category": "Insurance",
                "eligibility_days": 30,
                "monthly_cost_employee": 0.00,
                "monthly_cost_employer": 35.00,
                "employment_types": ["Full-Time"]
            },
            {
                "benefit_id": "BEN-INSURE-004",
                "benefit_name": "Long-Term Disability",
                "category": "Insurance",
                "eligibility_days": 30,
                "monthly_cost_employee": 20.00,
                "monthly_cost_employer": 30.00,
                "employment_types": ["Full-Time"]
            },
            {
                "benefit_id": "BEN-INSURE-005",
                "benefit_name": "Accidental Death & Dismemberment",
                "category": "Insurance",
                "eligibility_days": 1,
                "monthly_cost_employee": 0.00,
                "monthly_cost_employer": 10.00,
                "employment_types": ["Full-Time"]
            },
            # Wellness (3 programs)
            {
                "benefit_id": "BEN-WELL-001",
                "benefit_name": "Gym Membership Reimbursement",
                "category": "Wellness",
                "eligibility_days": 1,
                "monthly_cost_employee": 0.00,
                "monthly_cost_employer": 50.00,
                "employment_types": ["Full-Time", "Part-Time"]
            },
            {
                "benefit_id": "BEN-WELL-002",
                "benefit_name": "Employee Assistance Program",
                "category": "Wellness",
                "eligibility_days": 1,
                "monthly_cost_employee": 0.00,
                "monthly_cost_employer": 15.00,
                "employment_types": ["Full-Time", "Part-Time"]
            },
            {
                "benefit_id": "BEN-WELL-003",
                "benefit_name": "Wellness Coaching",
                "category": "Wellness",
                "eligibility_days": 30,
                "monthly_cost_employee": 0.00,
                "monthly_cost_employer": 25.00,
                "employment_types": ["Full-Time"]
            },
        ]
        
        # Sample employee data - would typically come from HR system
        employees_data = {
            "EMP-2025-5678": {
                "employee_name": "Alexandra Martinez",
                "employment_type": "Full-Time",
                "hire_date": datetime(2025, 3, 15),
                "enrolled_benefits": ["BEN-HEALTH-001", "BEN-HEALTH-003", "BEN-HEALTH-004", 
                                     "BEN-RETIRE-001", "BEN-INSURE-001", "BEN-INSURE-003", 
                                     "BEN-INSURE-005", "BEN-WELL-001", "BEN-WELL-002"]
            },
            "EMP-2025-5679": {
                "employee_name": "Marcus Johnson",
                "employment_type": "Full-Time",
                "hire_date": datetime(2025, 4, 1),
                "enrolled_benefits": ["BEN-HEALTH-002", "BEN-HEALTH-003", "BEN-RETIRE-001",
                                     "BEN-INSURE-001", "BEN-INSURE-003", "BEN-WELL-002"]
            },
            "EMP-2025-5680": {
                "employee_name": "Sophia Chen",
                "employment_type": "Full-Time",
                "hire_date": datetime(2025, 1, 10),
                "enrolled_benefits": ["BEN-HEALTH-001", "BEN-HEALTH-003", "BEN-HEALTH-004",
                                     "BEN-RETIRE-001", "BEN-RETIRE-003", "BEN-INSURE-001",
                                     "BEN-INSURE-002", "BEN-INSURE-003", "BEN-INSURE-004",
                                     "BEN-INSURE-005", "BEN-WELL-001", "BEN-WELL-002", "BEN-WELL-003"]
            },
            "EMP-2025-5681": {
                "employee_name": "David Thompson",
                "employment_type": "Part-Time",
                "hire_date": datetime(2025, 4, 20),
                "enrolled_benefits": ["BEN-WELL-001", "BEN-WELL-002"]
            },
            "EMP-2025-5682": {
                "employee_name": "Emily Rodriguez",
                "employment_type": "Full-Time",
                "hire_date": datetime(2025, 5, 5),
                "enrolled_benefits": ["BEN-INSURE-001", "BEN-INSURE-005", "BEN-WELL-002"]
            },
        }
        
        # Check if employee exists
        if employee_id not in employees_data:
            return [{"error": f"Employee {employee_id} not found"}]
        
        employee = employees_data[employee_id]
        
        # Calculate days since hire
        days_since_hire = (today - employee["hire_date"]).days
        
        # Calculate benefits eligible date (30 days for most benefits)
        benefits_eligible_date = employee["hire_date"] + timedelta(days=30)
        
        # Process benefits
        benefits_list = []
        for benefit in benefits_catalog:
            # Check eligibility based on employment type
            eligible = employee["employment_type"] in benefit["employment_types"]
            
            # Check eligibility based on tenure
            if eligible:
                eligible = days_since_hire >= benefit["eligibility_days"]
            
            # Check enrollment status
            enrolled = benefit["benefit_id"] in employee["enrolled_benefits"]
            
            # Determine status
            if not eligible:
                status = "Not Eligible"
            elif enrolled:
                status = "Active"
            else:
                status = "Pending"
            
            benefit_record = {
                "benefit_id": benefit["benefit_id"],
                "benefit_name": benefit["benefit_name"],
                "category": benefit["category"],
                "eligible": "Yes" if eligible else "No",
                "enrolled": "Yes" if enrolled else "No",
                "monthly_cost_employee": benefit["monthly_cost_employee"],
                "monthly_cost_employer": benefit["monthly_cost_employer"],
                "status": status
            }
            
            # Apply category filter if provided
            if benefit_category and benefit["category"] != benefit_category:
                continue
            
            benefits_list.append(benefit_record)
        
        # Build result
        result = {
            "employee_id": employee_id,
            "employee_name": employee["employee_name"],
            "employment_type": employee["employment_type"],
            "hire_date": employee["hire_date"].strftime("%Y-%m-%d"),
            "benefits_eligible_date": benefits_eligible_date.strftime("%Y-%m-%d"),
            "benefits": benefits_list
        }
        
        return [result]
        
    except Exception as e:
        return [{"error": f"Benefits eligibility verification failed: {str(e)}"}]

# Made with Bob