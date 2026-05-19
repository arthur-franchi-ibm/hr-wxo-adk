"""
HR-WXO-ADK - Recruitment Management Tool

This tool manages the candidate pipeline for job requisitions across different departments.
It tracks candidates through various stages of the recruitment process and identifies
requisitions requiring urgent attention based on time-to-fill metrics.

The tool includes realistic job requisitions with candidates in different stages
(Applied, Phone Screen, Interview, Offer, Hired, Rejected) suitable for HR demonstrations.
"""

from ibm_watsonx_orchestrate.agent_builder.tools import tool
from typing import Optional
from datetime import datetime, timedelta


@tool(description="Get candidate pipeline status for job requisitions and identify urgent hiring needs.")
def get_candidate_pipeline(job_req_id: Optional[str] = None, department: Optional[str] = None) -> list:
    """
    Retrieves the candidate pipeline for job requisitions with stage breakdown and urgency flags.

    Parameters:
    - job_req_id: Optional job requisition ID to filter (format: JR-YYYY-NNN)
    - department: Optional department name to filter

    Returns:
    - A list of dictionaries with keys:
        - 'job_req_id': Job requisition ID
        - 'position_title': Job title
        - 'department': Department name
        - 'location': Office location
        - 'candidates': List of candidate details with stage information
        - 'total_candidates': Total number of candidates
        - 'active_stage_breakdown': Dictionary with count per stage
        - 'days_open': Number of days since requisition opened
        - 'action': Urgency status (Urgent/Delayed/On Track)
    """
    try:
        # Current date for calculations
        today = datetime(2025, 5, 17)
        
        # Job requisitions with candidate pipelines - 10 requisitions across departments
        requisitions_data = [
            {
                "job_req_id": "JR-2025-001",
                "position_title": "Senior Software Engineer",
                "department": "Engineering",
                "location": "San Francisco, CA",
                "opened_date": today - timedelta(days=72),
                "candidates": [
                    {"candidate_id": "CAND-12345", "name": "Sarah Chen", "stage": "Offer", "applied_date": "2025-03-10"},
                    {"candidate_id": "CAND-12346", "name": "Michael Rodriguez", "stage": "Interview", "applied_date": "2025-03-15"},
                    {"candidate_id": "CAND-12347", "name": "Emily Watson", "stage": "Phone Screen", "applied_date": "2025-04-01"},
                    {"candidate_id": "CAND-12348", "name": "David Kim", "stage": "Applied", "applied_date": "2025-05-10"},
                    {"candidate_id": "CAND-12349", "name": "Jessica Brown", "stage": "Rejected", "applied_date": "2025-03-08"},
                ]
            },
            {
                "job_req_id": "JR-2025-002",
                "position_title": "HR Business Partner",
                "department": "Human Resources",
                "location": "New York, NY",
                "opened_date": today - timedelta(days=48),
                "candidates": [
                    {"candidate_id": "CAND-12350", "name": "Amanda Foster", "stage": "Interview", "applied_date": "2025-04-05"},
                    {"candidate_id": "CAND-12351", "name": "Robert Taylor", "stage": "Phone Screen", "applied_date": "2025-04-20"},
                    {"candidate_id": "CAND-12352", "name": "Lisa Anderson", "stage": "Applied", "applied_date": "2025-05-12"},
                    {"candidate_id": "CAND-12353", "name": "James Wilson", "stage": "Applied", "applied_date": "2025-05-14"},
                ]
            },
            {
                "job_req_id": "JR-2025-003",
                "position_title": "Product Manager",
                "department": "Product",
                "location": "Austin, TX",
                "opened_date": today - timedelta(days=35),
                "candidates": [
                    {"candidate_id": "CAND-12354", "name": "Rachel Green", "stage": "Offer", "applied_date": "2025-04-18"},
                    {"candidate_id": "CAND-12355", "name": "Thomas Martinez", "stage": "Interview", "applied_date": "2025-04-25"},
                    {"candidate_id": "CAND-12356", "name": "Jennifer Lee", "stage": "Phone Screen", "applied_date": "2025-05-05"},
                    {"candidate_id": "CAND-12357", "name": "Christopher Davis", "stage": "Applied", "applied_date": "2025-05-15"},
                    {"candidate_id": "CAND-12358", "name": "Michelle Garcia", "stage": "Rejected", "applied_date": "2025-04-12"},
                    {"candidate_id": "CAND-12359", "name": "Daniel Moore", "stage": "Rejected", "applied_date": "2025-04-15"},
                ]
            },
            {
                "job_req_id": "JR-2025-004",
                "position_title": "Data Analyst",
                "department": "Analytics",
                "location": "Remote",
                "opened_date": today - timedelta(days=65),
                "candidates": [
                    {"candidate_id": "CAND-12360", "name": "Kevin Johnson", "stage": "Interview", "applied_date": "2025-03-20"},
                    {"candidate_id": "CAND-12361", "name": "Nicole White", "stage": "Phone Screen", "applied_date": "2025-04-10"},
                    {"candidate_id": "CAND-12362", "name": "Brandon Harris", "stage": "Applied", "applied_date": "2025-05-08"},
                ]
            },
            {
                "job_req_id": "JR-2025-005",
                "position_title": "Marketing Manager",
                "department": "Marketing",
                "location": "Chicago, IL",
                "opened_date": today - timedelta(days=28),
                "candidates": [
                    {"candidate_id": "CAND-12363", "name": "Stephanie Clark", "stage": "Hired", "applied_date": "2025-04-22"},
                    {"candidate_id": "CAND-12364", "name": "Andrew Lewis", "stage": "Rejected", "applied_date": "2025-04-25"},
                    {"candidate_id": "CAND-12365", "name": "Melissa Walker", "stage": "Rejected", "applied_date": "2025-04-28"},
                ]
            },
            {
                "job_req_id": "JR-2025-006",
                "position_title": "Financial Analyst",
                "department": "Finance",
                "location": "Boston, MA",
                "opened_date": today - timedelta(days=52),
                "candidates": [
                    {"candidate_id": "CAND-12366", "name": "Matthew Hall", "stage": "Interview", "applied_date": "2025-04-02"},
                    {"candidate_id": "CAND-12367", "name": "Ashley Allen", "stage": "Phone Screen", "applied_date": "2025-04-18"},
                    {"candidate_id": "CAND-12368", "name": "Joshua Young", "stage": "Applied", "applied_date": "2025-05-10"},
                    {"candidate_id": "CAND-12369", "name": "Samantha King", "stage": "Applied", "applied_date": "2025-05-13"},
                    {"candidate_id": "CAND-12370", "name": "Ryan Wright", "stage": "Rejected", "applied_date": "2025-03-28"},
                ]
            },
            {
                "job_req_id": "JR-2025-007",
                "position_title": "UX Designer",
                "department": "Design",
                "location": "Seattle, WA",
                "opened_date": today - timedelta(days=41),
                "candidates": [
                    {"candidate_id": "CAND-12371", "name": "Lauren Scott", "stage": "Offer", "applied_date": "2025-04-12"},
                    {"candidate_id": "CAND-12372", "name": "Justin Torres", "stage": "Interview", "applied_date": "2025-04-20"},
                    {"candidate_id": "CAND-12373", "name": "Brittany Nguyen", "stage": "Phone Screen", "applied_date": "2025-05-01"},
                    {"candidate_id": "CAND-12374", "name": "Tyler Hill", "stage": "Applied", "applied_date": "2025-05-11"},
                ]
            },
            {
                "job_req_id": "JR-2025-008",
                "position_title": "DevOps Engineer",
                "department": "Engineering",
                "location": "Denver, CO",
                "opened_date": today - timedelta(days=78),
                "candidates": [
                    {"candidate_id": "CAND-12375", "name": "Eric Flores", "stage": "Phone Screen", "applied_date": "2025-03-05"},
                    {"candidate_id": "CAND-12376", "name": "Megan Green", "stage": "Applied", "applied_date": "2025-05-09"},
                    {"candidate_id": "CAND-12377", "name": "Nathan Adams", "stage": "Rejected", "applied_date": "2025-03-01"},
                    {"candidate_id": "CAND-12378", "name": "Kimberly Baker", "stage": "Rejected", "applied_date": "2025-03-12"},
                ]
            },
            {
                "job_req_id": "JR-2025-009",
                "position_title": "Sales Representative",
                "department": "Sales",
                "location": "Miami, FL",
                "opened_date": today - timedelta(days=22),
                "candidates": [
                    {"candidate_id": "CAND-12379", "name": "Brian Nelson", "stage": "Interview", "applied_date": "2025-04-28"},
                    {"candidate_id": "CAND-12380", "name": "Christina Carter", "stage": "Phone Screen", "applied_date": "2025-05-05"},
                    {"candidate_id": "CAND-12381", "name": "Gregory Mitchell", "stage": "Applied", "applied_date": "2025-05-14"},
                    {"candidate_id": "CAND-12382", "name": "Heather Perez", "stage": "Applied", "applied_date": "2025-05-16"},
                    {"candidate_id": "CAND-12383", "name": "Patrick Roberts", "stage": "Applied", "applied_date": "2025-05-16"},
                ]
            },
            {
                "job_req_id": "JR-2025-010",
                "position_title": "Customer Success Manager",
                "department": "Customer Success",
                "location": "Portland, OR",
                "opened_date": today - timedelta(days=58),
                "candidates": [
                    {"candidate_id": "CAND-12384", "name": "Victoria Turner", "stage": "Interview", "applied_date": "2025-03-25"},
                    {"candidate_id": "CAND-12385", "name": "Jonathan Phillips", "stage": "Phone Screen", "applied_date": "2025-04-15"},
                    {"candidate_id": "CAND-12386", "name": "Rebecca Campbell", "stage": "Applied", "applied_date": "2025-05-07"},
                    {"candidate_id": "CAND-12387", "name": "Steven Parker", "stage": "Rejected", "applied_date": "2025-03-18"},
                ]
            },
        ]
        
        # Process each requisition
        results = []
        for req in requisitions_data:
            # Calculate days open
            days_open = (today - req["opened_date"]).days
            
            # Count candidates by stage (excluding Hired and Rejected from active count)
            stage_breakdown = {}
            active_candidates = [c for c in req["candidates"] if c["stage"] not in ["Hired", "Rejected"]]
            
            for candidate in req["candidates"]:
                stage = candidate["stage"]
                stage_breakdown[stage] = stage_breakdown.get(stage, 0) + 1
            
            # Determine action based on days open
            if days_open > 60:
                action = "Urgent"
            elif days_open > 45:
                action = "Delayed"
            else:
                action = "On Track"
            
            # Build result record
            record = {
                "job_req_id": req["job_req_id"],
                "position_title": req["position_title"],
                "department": req["department"],
                "location": req["location"],
                "candidates": req["candidates"],
                "total_candidates": len(req["candidates"]),
                "active_candidates": len(active_candidates),
                "active_stage_breakdown": stage_breakdown,
                "days_open": days_open,
                "action": action
            }
            
            # Apply filters if provided
            if job_req_id and req["job_req_id"] != job_req_id:
                continue
            if department and req["department"] != department:
                continue
                
            results.append(record)
        
        return results
        
    except Exception as e:
        return [{"error": f"Candidate pipeline retrieval failed: {str(e)}"}]

# Made with Bob