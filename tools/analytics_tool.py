"""
HR-WXO-ADK - HR Analytics and Metrics Tool

This tool generates comprehensive HR metrics and analytics across multiple categories:
- Workforce Metrics: Headcount, turnover, retention, time-to-fill
- Diversity Metrics: Gender, ethnicity, age distribution
- Engagement Metrics: Employee satisfaction, eNPS, participation rates
- Cost Metrics: Cost per hire, total compensation, benefits costs

Provides data-driven insights for strategic HR decision-making.
"""

from ibm_watsonx_orchestrate.agent_builder.tools import tool
from typing import Optional
from datetime import datetime


@tool(description="Generate comprehensive HR metrics and analytics reports for strategic decision-making.")
def generate_hr_metrics(report_period: str = "Q1", metric_category: Optional[str] = None) -> list:
    """
    Generates HR analytics and metrics for a specified reporting period.

    Parameters:
    - report_period: Reporting period (default: "Q1", options: Q1/Q2/Q3/Q4/YTD/Annual)
    - metric_category: Optional filter by category (Workforce/Diversity/Engagement/Cost)

    Returns:
    - A list of dictionaries with keys:
        - 'report_period': Reporting period
        - 'report_date': Date report was generated
        - 'workforce_metrics': Dictionary with workforce KPIs
        - 'diversity_metrics': Dictionary with diversity and inclusion metrics
        - 'engagement_metrics': Dictionary with employee engagement data
        - 'cost_metrics': Dictionary with HR cost analytics
    """
    try:
        # Current date for report
        today = datetime(2025, 5, 17)
        
        # Define metrics based on report period
        # Q1 2025 metrics (January - March)
        if report_period.upper() in ["Q1", "Q1-2025"]:
            workforce_metrics = {
                "total_headcount": 487,
                "new_hires": 42,
                "terminations": 18,
                "voluntary_turnover_rate": 2.9,  # percentage
                "involuntary_turnover_rate": 0.8,
                "retention_rate": 96.3,
                "average_tenure_years": 4.2,
                "average_time_to_fill_days": 38,
                "open_positions": 15,
                "internal_mobility_rate": 8.5,
                "promotion_rate": 5.2,
                "department_breakdown": {
                    "Engineering": 145,
                    "Sales": 98,
                    "Marketing": 67,
                    "Product": 52,
                    "Finance": 38,
                    "Human Resources": 24,
                    "Customer Success": 35,
                    "Operations": 28
                }
            }
            
            diversity_metrics = {
                "gender_distribution": {
                    "Female": 48.2,  # percentage
                    "Male": 50.1,
                    "Non-binary": 1.5,
                    "Prefer not to say": 0.2
                },
                "ethnicity_distribution": {
                    "Asian": 28.5,
                    "Black or African American": 12.3,
                    "Hispanic or Latino": 15.8,
                    "White": 38.2,
                    "Two or more races": 4.1,
                    "Other": 1.1
                },
                "age_distribution": {
                    "Under 25": 8.2,
                    "25-34": 42.5,
                    "35-44": 31.2,
                    "45-54": 13.8,
                    "55+": 4.3
                },
                "leadership_diversity": {
                    "Female_in_leadership": 42.0,
                    "Minority_in_leadership": 38.5
                },
                "pay_equity_index": 0.98  # 1.0 = perfect equity
            }
            
            engagement_metrics = {
                "employee_satisfaction_score": 7.8,  # out of 10
                "eNPS": 42,  # Employee Net Promoter Score (-100 to 100)
                "survey_participation_rate": 87.5,
                "training_completion_rate": 92.3,
                "average_training_hours_per_employee": 28.5,
                "performance_review_completion": 98.2,
                "benefits_enrollment_rate": 94.7,
                "wellness_program_participation": 68.3,
                "internal_referral_rate": 22.5,
                "exit_interview_completion": 88.9,
                "top_engagement_drivers": [
                    "Career development opportunities",
                    "Work-life balance",
                    "Compensation and benefits",
                    "Company culture",
                    "Management support"
                ],
                "areas_for_improvement": [
                    "Cross-department collaboration",
                    "Recognition programs",
                    "Communication transparency"
                ]
            }
            
            cost_metrics = {
                "total_compensation_cost": 48750000,  # USD
                "average_salary": 98500,
                "cost_per_hire": 4250,
                "total_benefits_cost": 8520000,
                "benefits_cost_per_employee": 17500,
                "training_investment": 1385000,
                "training_cost_per_employee": 2845,
                "recruitment_cost": 178500,
                "turnover_cost": 756000,
                "total_hr_budget": 59589500,
                "hr_cost_as_percentage_of_revenue": 4.2,
                "compensation_breakdown": {
                    "Base_salary": 68.5,  # percentage
                    "Bonuses": 12.3,
                    "Stock_options": 8.7,
                    "Benefits": 10.5
                }
            }
        
        # Q2 2025 metrics (April - June) - projected
        elif report_period.upper() in ["Q2", "Q2-2025"]:
            workforce_metrics = {
                "total_headcount": 502,
                "new_hires": 38,
                "terminations": 23,
                "voluntary_turnover_rate": 3.5,
                "involuntary_turnover_rate": 1.1,
                "retention_rate": 95.4,
                "average_tenure_years": 4.3,
                "average_time_to_fill_days": 42,
                "open_positions": 18,
                "internal_mobility_rate": 9.2,
                "promotion_rate": 6.1,
                "department_breakdown": {
                    "Engineering": 152,
                    "Sales": 102,
                    "Marketing": 70,
                    "Product": 55,
                    "Finance": 39,
                    "Human Resources": 25,
                    "Customer Success": 37,
                    "Operations": 22
                }
            }
            
            diversity_metrics = {
                "gender_distribution": {
                    "Female": 49.1,
                    "Male": 49.2,
                    "Non-binary": 1.5,
                    "Prefer not to say": 0.2
                },
                "ethnicity_distribution": {
                    "Asian": 29.2,
                    "Black or African American": 12.8,
                    "Hispanic or Latino": 16.1,
                    "White": 37.1,
                    "Two or more races": 4.2,
                    "Other": 0.6
                },
                "age_distribution": {
                    "Under 25": 9.1,
                    "25-34": 43.2,
                    "35-44": 30.5,
                    "45-54": 13.5,
                    "55+": 3.7
                },
                "leadership_diversity": {
                    "Female_in_leadership": 43.5,
                    "Minority_in_leadership": 39.8
                },
                "pay_equity_index": 0.99
            }
            
            engagement_metrics = {
                "employee_satisfaction_score": 8.1,
                "eNPS": 48,
                "survey_participation_rate": 89.2,
                "training_completion_rate": 94.1,
                "average_training_hours_per_employee": 31.2,
                "performance_review_completion": 99.1,
                "benefits_enrollment_rate": 95.3,
                "wellness_program_participation": 71.5,
                "internal_referral_rate": 24.8,
                "exit_interview_completion": 91.3,
                "top_engagement_drivers": [
                    "Career development opportunities",
                    "Compensation and benefits",
                    "Work-life balance",
                    "Company culture",
                    "Innovation and technology"
                ],
                "areas_for_improvement": [
                    "Recognition programs",
                    "Communication transparency",
                    "Workload management"
                ]
            }
            
            cost_metrics = {
                "total_compensation_cost": 50250000,
                "average_salary": 100100,
                "cost_per_hire": 4380,
                "total_benefits_cost": 8785000,
                "benefits_cost_per_employee": 17500,
                "training_investment": 1565000,
                "training_cost_per_employee": 3118,
                "recruitment_cost": 166440,
                "turnover_cost": 966000,
                "total_hr_budget": 61732440,
                "hr_cost_as_percentage_of_revenue": 4.1,
                "compensation_breakdown": {
                    "Base_salary": 68.2,
                    "Bonuses": 12.8,
                    "Stock_options": 9.1,
                    "Benefits": 9.9
                }
            }
        
        # Default to Q1 if period not recognized
        else:
            workforce_metrics = {
                "total_headcount": 487,
                "new_hires": 42,
                "terminations": 18,
                "voluntary_turnover_rate": 2.9,
                "involuntary_turnover_rate": 0.8,
                "retention_rate": 96.3,
                "average_tenure_years": 4.2,
                "average_time_to_fill_days": 38,
                "open_positions": 15,
                "internal_mobility_rate": 8.5,
                "promotion_rate": 5.2,
                "department_breakdown": {
                    "Engineering": 145,
                    "Sales": 98,
                    "Marketing": 67,
                    "Product": 52,
                    "Finance": 38,
                    "Human Resources": 24,
                    "Customer Success": 35,
                    "Operations": 28
                }
            }
            
            diversity_metrics = {
                "gender_distribution": {
                    "Female": 48.2,
                    "Male": 50.1,
                    "Non-binary": 1.5,
                    "Prefer not to say": 0.2
                },
                "ethnicity_distribution": {
                    "Asian": 28.5,
                    "Black or African American": 12.3,
                    "Hispanic or Latino": 15.8,
                    "White": 38.2,
                    "Two or more races": 4.1,
                    "Other": 1.1
                },
                "age_distribution": {
                    "Under 25": 8.2,
                    "25-34": 42.5,
                    "35-44": 31.2,
                    "45-54": 13.8,
                    "55+": 4.3
                },
                "leadership_diversity": {
                    "Female_in_leadership": 42.0,
                    "Minority_in_leadership": 38.5
                },
                "pay_equity_index": 0.98
            }
            
            engagement_metrics = {
                "employee_satisfaction_score": 7.8,
                "eNPS": 42,
                "survey_participation_rate": 87.5,
                "training_completion_rate": 92.3,
                "average_training_hours_per_employee": 28.5,
                "performance_review_completion": 98.2,
                "benefits_enrollment_rate": 94.7,
                "wellness_program_participation": 68.3,
                "internal_referral_rate": 22.5,
                "exit_interview_completion": 88.9,
                "top_engagement_drivers": [
                    "Career development opportunities",
                    "Work-life balance",
                    "Compensation and benefits",
                    "Company culture",
                    "Management support"
                ],
                "areas_for_improvement": [
                    "Cross-department collaboration",
                    "Recognition programs",
                    "Communication transparency"
                ]
            }
            
            cost_metrics = {
                "total_compensation_cost": 48750000,
                "average_salary": 98500,
                "cost_per_hire": 4250,
                "total_benefits_cost": 8520000,
                "benefits_cost_per_employee": 17500,
                "training_investment": 1385000,
                "training_cost_per_employee": 2845,
                "recruitment_cost": 178500,
                "turnover_cost": 756000,
                "total_hr_budget": 59589500,
                "hr_cost_as_percentage_of_revenue": 4.2,
                "compensation_breakdown": {
                    "Base_salary": 68.5,
                    "Bonuses": 12.3,
                    "Stock_options": 8.7,
                    "Benefits": 10.5
                }
            }
        
        # Build result based on category filter
        result = {
            "report_period": report_period,
            "report_date": today.strftime("%Y-%m-%d"),
        }
        
        if not metric_category or metric_category.lower() == "workforce":
            result["workforce_metrics"] = workforce_metrics
        
        if not metric_category or metric_category.lower() == "diversity":
            result["diversity_metrics"] = diversity_metrics
        
        if not metric_category or metric_category.lower() == "engagement":
            result["engagement_metrics"] = engagement_metrics
        
        if not metric_category or metric_category.lower() == "cost":
            result["cost_metrics"] = cost_metrics
        
        return [result]
        
    except Exception as e:
        return [{"error": f"HR metrics generation failed: {str(e)}"}]

# Made with Bob