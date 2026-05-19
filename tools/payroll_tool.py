"""
HR-WXO-ADK - Payroll Calculation Tool

This tool calculates payroll for employees based on pay period, including gross pay,
deductions (federal tax, state tax, social security, medicare, health insurance, 401k),
and net pay. It supports both salaried and hourly employees.

Standard deduction rates:
- Federal Tax: 15%
- State Tax: 5%
- Social Security: 6.2%
- Medicare: 1.45%
"""

from ibm_watsonx_orchestrate.agent_builder.tools import tool
from typing import Optional
import pandas as pd


@tool(description="Calculate payroll for employees including gross pay, deductions, and net pay.")
def calculate_payroll(pay_period_start: str, pay_period_end: str, department: Optional[str] = None) -> list:
    """
    Calculates payroll for employees for a specified pay period.

    Parameters:
    - pay_period_start: Start date of pay period (format: YYYY-MM-DD)
    - pay_period_end: End date of pay period (format: YYYY-MM-DD)
    - department: Optional department filter

    Returns:
    - A list of dictionaries with keys:
        - 'employee_id': Employee identifier
        - 'employee_name': Full name of employee
        - 'department': Department name
        - 'pay_type': Salary or Hourly
        - 'gross_pay': Total earnings before deductions
        - 'deductions': Dictionary with breakdown of all deductions
        - 'total_deductions': Sum of all deductions
        - 'net_pay': Take-home pay after deductions
        - 'payment_method': Direct Deposit or Check
        - 'status': Processing status (Processed/Pending/Review)
    """
    try:
        # Employee payroll data - 18 employees across departments
        # Mix of salaried and hourly employees with realistic compensation
        payroll_data = [
            {
                "employee_id": "EMP-2025-5678",
                "employee_name": "Alexandra Martinez",
                "department": "Engineering",
                "pay_type": "Salary",
                "annual_salary": 120000.00,
                "hours_worked": None,
                "hourly_rate": None,
                "health_insurance": 250.00,
                "retirement_401k": 461.54,  # 6% of biweekly gross
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5679",
                "employee_name": "Marcus Johnson",
                "department": "Sales",
                "pay_type": "Salary",
                "annual_salary": 85000.00,
                "hours_worked": None,
                "hourly_rate": None,
                "health_insurance": 180.00,
                "retirement_401k": 196.15,
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5680",
                "employee_name": "Sophia Chen",
                "department": "Marketing",
                "pay_type": "Salary",
                "annual_salary": 95000.00,
                "hours_worked": None,
                "hourly_rate": None,
                "health_insurance": 250.00,
                "retirement_401k": 219.23,
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5681",
                "employee_name": "David Thompson",
                "department": "Finance",
                "pay_type": "Salary",
                "annual_salary": 110000.00,
                "hours_worked": None,
                "hourly_rate": None,
                "health_insurance": 250.00,
                "retirement_401k": 253.85,
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5682",
                "employee_name": "Emily Rodriguez",
                "department": "Human Resources",
                "pay_type": "Salary",
                "annual_salary": 78000.00,
                "hours_worked": None,
                "hourly_rate": None,
                "health_insurance": 180.00,
                "retirement_401k": 180.00,
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5683",
                "employee_name": "James Wilson",
                "department": "Product",
                "pay_type": "Salary",
                "annual_salary": 105000.00,
                "hours_worked": None,
                "hourly_rate": None,
                "health_insurance": 250.00,
                "retirement_401k": 242.31,
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5684",
                "employee_name": "Olivia Anderson",
                "department": "Design",
                "pay_type": "Salary",
                "annual_salary": 88000.00,
                "hours_worked": None,
                "hourly_rate": None,
                "health_insurance": 180.00,
                "retirement_401k": 203.08,
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5685",
                "employee_name": "William Brown",
                "department": "Customer Success",
                "pay_type": "Salary",
                "annual_salary": 72000.00,
                "hours_worked": None,
                "hourly_rate": None,
                "health_insurance": 180.00,
                "retirement_401k": 166.15,
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5686",
                "employee_name": "Isabella Garcia",
                "department": "Engineering",
                "pay_type": "Salary",
                "annual_salary": 115000.00,
                "hours_worked": None,
                "hourly_rate": None,
                "health_insurance": 250.00,
                "retirement_401k": 265.38,
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5687",
                "employee_name": "Ethan Martinez",
                "department": "Sales",
                "pay_type": "Salary",
                "annual_salary": 90000.00,
                "hours_worked": None,
                "hourly_rate": None,
                "health_insurance": 180.00,
                "retirement_401k": 207.69,
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5688",
                "employee_name": "Ava Taylor",
                "department": "Marketing",
                "pay_type": "Hourly",
                "annual_salary": None,
                "hours_worked": 80,
                "hourly_rate": 35.00,
                "health_insurance": 180.00,
                "retirement_401k": 162.00,
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5689",
                "employee_name": "Noah Davis",
                "department": "Finance",
                "pay_type": "Salary",
                "annual_salary": 98000.00,
                "hours_worked": None,
                "hourly_rate": None,
                "health_insurance": 250.00,
                "retirement_401k": 226.15,
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5690",
                "employee_name": "Mia Wilson",
                "department": "Human Resources",
                "pay_type": "Hourly",
                "annual_salary": None,
                "hours_worked": 80,
                "hourly_rate": 28.00,
                "health_insurance": 180.00,
                "retirement_401k": 129.60,
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5691",
                "employee_name": "Liam Moore",
                "department": "Product",
                "pay_type": "Salary",
                "annual_salary": 102000.00,
                "hours_worked": None,
                "hourly_rate": None,
                "health_insurance": 250.00,
                "retirement_401k": 235.38,
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5692",
                "employee_name": "Emma Jackson",
                "department": "Design",
                "pay_type": "Hourly",
                "annual_salary": None,
                "hours_worked": 80,
                "hourly_rate": 32.00,
                "health_insurance": 180.00,
                "retirement_401k": 147.20,
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5693",
                "employee_name": "Oliver White",
                "department": "Customer Success",
                "pay_type": "Hourly",
                "annual_salary": None,
                "hours_worked": 80,
                "hourly_rate": 26.00,
                "health_insurance": 180.00,
                "retirement_401k": 119.60,
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5694",
                "employee_name": "Charlotte Harris",
                "department": "Engineering",
                "pay_type": "Salary",
                "annual_salary": 125000.00,
                "hours_worked": None,
                "hourly_rate": None,
                "health_insurance": 250.00,
                "retirement_401k": 288.46,
                "payment_method": "Direct Deposit"
            },
            {
                "employee_id": "EMP-2025-5695",
                "employee_name": "Benjamin Clark",
                "department": "Sales",
                "pay_type": "Hourly",
                "annual_salary": None,
                "hours_worked": 80,
                "hourly_rate": 30.00,
                "health_insurance": 180.00,
                "retirement_401k": 138.00,
                "payment_method": "Direct Deposit"
            },
        ]
        
        # Process payroll for each employee
        results = []
        for emp in payroll_data:
            # Calculate gross pay
            if emp["pay_type"] == "Salary":
                # Biweekly salary (26 pay periods per year)
                gross_pay = round(emp["annual_salary"] / 26, 2)
            else:  # Hourly
                gross_pay = round(emp["hours_worked"] * emp["hourly_rate"], 2)
            
            # Calculate deductions
            federal_tax = round(gross_pay * 0.15, 2)
            state_tax = round(gross_pay * 0.05, 2)
            social_security = round(gross_pay * 0.062, 2)
            medicare = round(gross_pay * 0.0145, 2)
            health_insurance = emp["health_insurance"]
            retirement_401k = emp["retirement_401k"]
            
            # Total deductions
            total_deductions = round(
                federal_tax + state_tax + social_security + medicare + 
                health_insurance + retirement_401k, 2
            )
            
            # Net pay
            net_pay = round(gross_pay - total_deductions, 2)
            
            # Build result record
            record = {
                "employee_id": emp["employee_id"],
                "employee_name": emp["employee_name"],
                "department": emp["department"],
                "pay_type": emp["pay_type"],
                "gross_pay": gross_pay,
                "deductions": {
                    "federal_tax": federal_tax,
                    "state_tax": state_tax,
                    "social_security": social_security,
                    "medicare": medicare,
                    "health_insurance": health_insurance,
                    "retirement_401k": retirement_401k
                },
                "total_deductions": total_deductions,
                "net_pay": net_pay,
                "payment_method": emp["payment_method"],
                "status": "Processed"
            }
            
            # Apply department filter if provided
            if department and emp["department"] != department:
                continue
            
            results.append(record)
        
        return results
        
    except Exception as e:
        return [{"error": f"Payroll calculation failed: {str(e)}"}]

# Made with Bob