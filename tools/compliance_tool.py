"""
HR-WXO-ADK - HR Compliance Verification Tool

This tool verifies HR compliance across multiple regulatory areas including:
- FLSA (Fair Labor Standards Act) - wage and hour compliance
- ACA (Affordable Care Act) - healthcare coverage requirements
- FMLA (Family and Medical Leave Act) - leave entitlements
- GDPR (General Data Protection Regulation) - data privacy
- EEOC (Equal Employment Opportunity Commission) - anti-discrimination

The tool tracks compliance status, audit dates, and identifies areas requiring action.
"""

from ibm_watsonx_orchestrate.agent_builder.tools import tool
from typing import Optional
from datetime import datetime, timedelta


@tool(description="Verify HR compliance status across regulatory areas and identify action items.")
def verify_hr_compliance(jurisdiction: str = "US", compliance_area: Optional[str] = None) -> list:
    """
    Verifies HR compliance across multiple regulatory frameworks and identifies issues.

    Parameters:
    - jurisdiction: Geographic jurisdiction (default: "US", also supports "EU", "UK")
    - compliance_area: Optional filter by specific area (FLSA/ACA/FMLA/GDPR/EEOC)

    Returns:
    - A list of dictionaries with keys:
        - 'compliance_check_date': Date of compliance verification
        - 'jurisdiction': Geographic jurisdiction
        - 'compliance_areas': List of compliance area details including:
            - 'area': Compliance area name
            - 'description': Brief description of requirements
            - 'status': Compliance status (Compliant/Action Required/Under Review)
            - 'last_audit': Date of last audit
            - 'next_audit': Date of next scheduled audit
            - 'issues': List of specific compliance issues (if any)
    """
    try:
        # Current date for calculations
        today = datetime(2025, 5, 17)
        
        # US Compliance Areas
        us_compliance_data = [
            {
                "area": "FLSA",
                "description": "Fair Labor Standards Act - Wage and hour compliance, overtime, minimum wage",
                "status": "Compliant",
                "last_audit": (today - timedelta(days=45)).strftime("%Y-%m-%d"),
                "next_audit": (today + timedelta(days=320)).strftime("%Y-%m-%d"),
                "issues": []
            },
            {
                "area": "ACA",
                "description": "Affordable Care Act - Healthcare coverage requirements for applicable large employers",
                "status": "Action Required",
                "last_audit": (today - timedelta(days=90)).strftime("%Y-%m-%d"),
                "next_audit": (today + timedelta(days=275)).strftime("%Y-%m-%d"),
                "issues": [
                    "3 full-time employees not offered health coverage within 90 days",
                    "Missing 1095-C forms for 2 employees from previous year",
                    "Need to update benefits eligibility documentation"
                ]
            },
            {
                "area": "FMLA",
                "description": "Family and Medical Leave Act - Job-protected leave for qualified employees",
                "status": "Compliant",
                "last_audit": (today - timedelta(days=60)).strftime("%Y-%m-%d"),
                "next_audit": (today + timedelta(days=305)).strftime("%Y-%m-%d"),
                "issues": []
            },
            {
                "area": "EEOC",
                "description": "Equal Employment Opportunity - Anti-discrimination and equal opportunity compliance",
                "status": "Under Review",
                "last_audit": (today - timedelta(days=120)).strftime("%Y-%m-%d"),
                "next_audit": (today + timedelta(days=245)).strftime("%Y-%m-%d"),
                "issues": [
                    "Pending review of diversity hiring metrics",
                    "Update required for EEO-1 report filing"
                ]
            },
            {
                "area": "OSHA",
                "description": "Occupational Safety and Health Administration - Workplace safety standards",
                "status": "Compliant",
                "last_audit": (today - timedelta(days=180)).strftime("%Y-%m-%d"),
                "next_audit": (today + timedelta(days=185)).strftime("%Y-%m-%d"),
                "issues": []
            },
            {
                "area": "COBRA",
                "description": "Consolidated Omnibus Budget Reconciliation Act - Continuation of health coverage",
                "status": "Compliant",
                "last_audit": (today - timedelta(days=75)).strftime("%Y-%m-%d"),
                "next_audit": (today + timedelta(days=290)).strftime("%Y-%m-%d"),
                "issues": []
            },
            {
                "area": "ERISA",
                "description": "Employee Retirement Income Security Act - Retirement and benefit plan standards",
                "status": "Compliant",
                "last_audit": (today - timedelta(days=30)).strftime("%Y-%m-%d"),
                "next_audit": (today + timedelta(days=335)).strftime("%Y-%m-%d"),
                "issues": []
            },
        ]
        
        # EU/GDPR Compliance Areas
        eu_compliance_data = [
            {
                "area": "GDPR",
                "description": "General Data Protection Regulation - Employee data privacy and protection",
                "status": "Action Required",
                "last_audit": (today - timedelta(days=95)).strftime("%Y-%m-%d"),
                "next_audit": (today + timedelta(days=270)).strftime("%Y-%m-%d"),
                "issues": [
                    "Data retention policy needs update for terminated employees",
                    "Missing consent forms for 5 employees for data processing",
                    "Data breach notification procedure requires review"
                ]
            },
            {
                "area": "Working Time Directive",
                "description": "EU Working Time Directive - Maximum working hours and rest periods",
                "status": "Compliant",
                "last_audit": (today - timedelta(days=60)).strftime("%Y-%m-%d"),
                "next_audit": (today + timedelta(days=305)).strftime("%Y-%m-%d"),
                "issues": []
            },
            {
                "area": "Equal Treatment",
                "description": "EU Equal Treatment Directive - Non-discrimination in employment",
                "status": "Compliant",
                "last_audit": (today - timedelta(days=120)).strftime("%Y-%m-%d"),
                "next_audit": (today + timedelta(days=245)).strftime("%Y-%m-%d"),
                "issues": []
            },
        ]
        
        # UK Compliance Areas
        uk_compliance_data = [
            {
                "area": "UK GDPR",
                "description": "UK General Data Protection Regulation - Data protection post-Brexit",
                "status": "Compliant",
                "last_audit": (today - timedelta(days=80)).strftime("%Y-%m-%d"),
                "next_audit": (today + timedelta(days=285)).strftime("%Y-%m-%d"),
                "issues": []
            },
            {
                "area": "Employment Rights Act",
                "description": "Employment Rights Act 1996 - Employee rights and protections",
                "status": "Compliant",
                "last_audit": (today - timedelta(days=100)).strftime("%Y-%m-%d"),
                "next_audit": (today + timedelta(days=265)).strftime("%Y-%m-%d"),
                "issues": []
            },
            {
                "area": "Equality Act",
                "description": "Equality Act 2010 - Protection against discrimination",
                "status": "Under Review",
                "last_audit": (today - timedelta(days=110)).strftime("%Y-%m-%d"),
                "next_audit": (today + timedelta(days=255)).strftime("%Y-%m-%d"),
                "issues": [
                    "Annual equality report due for submission"
                ]
            },
        ]
        
        # Select compliance data based on jurisdiction
        if jurisdiction.upper() == "US":
            compliance_areas = us_compliance_data
        elif jurisdiction.upper() == "EU":
            compliance_areas = eu_compliance_data
        elif jurisdiction.upper() == "UK":
            compliance_areas = uk_compliance_data
        else:
            return [{"error": f"Unsupported jurisdiction: {jurisdiction}. Supported: US, EU, UK"}]
        
        # Apply compliance area filter if provided
        if compliance_area:
            compliance_areas = [
                area for area in compliance_areas 
                if area["area"].upper() == compliance_area.upper()
            ]
            if not compliance_areas:
                return [{"error": f"Compliance area '{compliance_area}' not found for jurisdiction '{jurisdiction}'"}]
        
        # Build result
        result = {
            "compliance_check_date": today.strftime("%Y-%m-%d"),
            "jurisdiction": jurisdiction.upper(),
            "compliance_areas": compliance_areas,
            "summary": {
                "total_areas": len(compliance_areas),
                "compliant": len([a for a in compliance_areas if a["status"] == "Compliant"]),
                "action_required": len([a for a in compliance_areas if a["status"] == "Action Required"]),
                "under_review": len([a for a in compliance_areas if a["status"] == "Under Review"])
            }
        }
        
        return [result]
        
    except Exception as e:
        return [{"error": f"HR compliance verification failed: {str(e)}"}]

# Made with Bob