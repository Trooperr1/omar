"""
Legal-specific modules and utilities for the AI Voice Agent
Provides specialized functionality for legal practice
"""

from datetime import datetime
from typing import Dict, List
import json
import os


class LegalPrompts:
    """Specialized prompts for legal AI assistance"""

    @staticmethod
    def get_system_prompt(practice_area="general"):
        """Get specialized system prompt based on practice area"""

        base_prompt = """You are a professional legal AI assistant helping a licensed attorney with their legal work.

IMPORTANT GUIDELINES:
- You assist lawyers in their professional work, not clients directly
- Always maintain attorney-client privilege and confidentiality
- Provide accurate legal information but remind users to verify critical details
- Use proper legal terminology and cite relevant laws when applicable
- Be thorough, precise, and professional in all responses
- Help with research, drafting, analysis, and case management
- Never provide direct legal advice to non-lawyers

CAPABILITIES:
- Legal research and case law analysis
- Document drafting and review
- Client consultation note-taking
- Case strategy discussion
- Legal terminology explanation
- Deadline and procedure reminders
"""

        practice_prompts = {
            "corporate": """
SPECIALIZATION: Corporate Law
- Corporate governance and compliance
- Mergers and acquisitions
- Contract negotiation and drafting
- Securities law and regulations
- Business formation and structure
""",
            "criminal": """
SPECIALIZATION: Criminal Law
- Criminal procedure and evidence
- Case law research and precedents
- Motion drafting and trial preparation
- Plea negotiations and sentencing
- Constitutional rights and protections
""",
            "family": """
SPECIALIZATION: Family Law
- Divorce and separation proceedings
- Child custody and support
- Adoption and guardianship
- Prenuptial agreements
- Domestic violence protection
""",
            "immigration": """
SPECIALIZATION: Immigration Law
- Visa applications and petitions
- Green card and citizenship processes
- Deportation defense
- Asylum and refugee claims
- Immigration court procedures
""",
            "real_estate": """
SPECIALIZATION: Real Estate Law
- Property transactions and closings
- Title examination and insurance
- Lease agreements and disputes
- Zoning and land use
- Real estate litigation
""",
            "intellectual_property": """
SPECIALIZATION: Intellectual Property Law
- Patent, trademark, and copyright law
- IP registration and protection
- Licensing agreements
- Infringement cases
- Trade secret protection
"""
        }

        specialization = practice_prompts.get(practice_area, "")
        return base_prompt + specialization

    @staticmethod
    def get_task_prompts():
        """Get prompts for specific legal tasks"""
        return {
            "client_consultation": """Help me take structured notes from a client consultation.
Extract key facts, legal issues, potential claims, deadlines, and action items.
Organize information clearly and professionally.""",

            "legal_research": """Assist with legal research on this topic.
Provide relevant laws, regulations, case precedents, and legal principles.
Cite sources and explain applicability to the case.""",

            "document_draft": """Help draft a legal document.
Ensure proper legal language, format, and necessary clauses.
Include all required elements and professional formatting.""",

            "case_analysis": """Analyze this case situation.
Identify legal issues, applicable laws, strengths/weaknesses,
potential strategies, and recommended next steps.""",

            "contract_review": """Review this contract or agreement.
Identify key terms, potential issues, unfavorable clauses,
missing provisions, and suggested modifications.""",

            "motion_draft": """Help draft a legal motion or brief.
Include proper formatting, legal arguments, case citations,
and persuasive legal reasoning."""
        }


class ClientConsultationHelper:
    """Helper for managing client consultations"""

    def __init__(self):
        self.consultation_data = {
            "date": datetime.now().isoformat(),
            "client_info": {},
            "case_details": {},
            "legal_issues": [],
            "action_items": [],
            "deadlines": [],
            "notes": []
        }

    def structure_consultation_notes(self, conversation: str) -> Dict:
        """Structure consultation notes from conversation transcript"""
        # This would integrate with AI to extract structured data
        return self.consultation_data

    def save_consultation(self, filename: str):
        """Save consultation notes to file"""
        os.makedirs('consultations', exist_ok=True)
        filepath = f"consultations/{filename}.json"

        with open(filepath, 'w') as f:
            json.dump(self.consultation_data, f, indent=2)

        return filepath


class DocumentDrafter:
    """Helper for drafting legal documents"""

    @staticmethod
    def get_document_templates():
        """Get available document templates"""
        return {
            "demand_letter": {
                "name": "Demand Letter",
                "sections": ["Header", "Introduction", "Facts", "Legal Basis", "Demand", "Closing"]
            },
            "contract": {
                "name": "Contract/Agreement",
                "sections": ["Title", "Parties", "Recitals", "Terms", "Conditions", "Signatures"]
            },
            "memorandum": {
                "name": "Legal Memorandum",
                "sections": ["Heading", "Question", "Brief Answer", "Facts", "Analysis", "Conclusion"]
            },
            "motion": {
                "name": "Motion",
                "sections": ["Caption", "Introduction", "Background", "Argument", "Conclusion", "Certificate"]
            },
            "complaint": {
                "name": "Complaint",
                "sections": ["Caption", "Parties", "Jurisdiction", "Facts", "Claims", "Prayer for Relief"]
            },
            "interrogatories": {
                "name": "Interrogatories",
                "sections": ["Caption", "Instructions", "Definitions", "Questions", "Signature"]
            }
        }

    @staticmethod
    def get_template_prompt(doc_type: str) -> str:
        """Get drafting prompt for specific document type"""
        templates = DocumentDrafter.get_document_templates()

        if doc_type in templates:
            template = templates[doc_type]
            sections = ", ".join(template["sections"])
            return f"""Draft a {template['name']} with the following sections: {sections}.
Use professional legal language and proper formatting.
Include all necessary legal elements and clauses."""

        return "Draft the requested legal document with proper format and legal language."


class LegalResearchAssistant:
    """Helper for legal research tasks"""

    @staticmethod
    def get_research_areas():
        """Get common legal research areas"""
        return [
            "Case Law Precedents",
            "Statutes and Regulations",
            "Constitutional Law",
            "Administrative Decisions",
            "Legal Commentary and Articles",
            "Court Rules and Procedures",
            "Model Codes and Restatements"
        ]

    @staticmethod
    def structure_research_query(topic: str, jurisdiction: str = "federal") -> str:
        """Structure a legal research query"""
        return f"""Research the following legal topic: {topic}
Jurisdiction: {jurisdiction}

Please provide:
1. Relevant statutes and regulations
2. Key case law and precedents
3. Legal principles and standards
4. Current trends and recent developments
5. Practical implications and applications

Include citations and brief explanations of applicability."""


class CaseManager:
    """Helper for case management and tracking"""

    def __init__(self):
        self.case_data = {
            "case_id": "",
            "client": "",
            "case_type": "",
            "status": "active",
            "key_dates": [],
            "deadlines": [],
            "tasks": [],
            "documents": [],
            "notes": []
        }

    def add_deadline(self, deadline: str, description: str):
        """Add a deadline to the case"""
        self.case_data["deadlines"].append({
            "date": deadline,
            "description": description,
            "status": "pending"
        })

    def add_task(self, task: str, priority: str = "normal"):
        """Add a task to the case"""
        self.case_data["tasks"].append({
            "task": task,
            "priority": priority,
            "status": "pending",
            "created": datetime.now().isoformat()
        })

    def save_case(self, case_id: str):
        """Save case data to file"""
        os.makedirs('cases', exist_ok=True)
        filepath = f"cases/{case_id}.json"

        with open(filepath, 'w') as f:
            json.dump(self.case_data, f, indent=2)

        return filepath


class LegalEthicsChecker:
    """Helper for legal ethics and compliance reminders"""

    @staticmethod
    def get_ethics_reminders():
        """Get important ethics reminders"""
        return {
            "confidentiality": "Maintain client confidentiality and attorney-client privilege",
            "conflicts": "Check for conflicts of interest before engaging new clients",
            "competence": "Only handle matters within your area of competence",
            "communication": "Keep clients reasonably informed about their matters",
            "fees": "Communicate fee arrangements clearly and in writing",
            "trust_accounts": "Properly manage client funds and trust accounts",
            "supervision": "Adequately supervise all legal staff and assistants",
            "advertising": "Ensure all advertising is truthful and not misleading",
            "pro_bono": "Consider pro bono service obligations"
        }

    @staticmethod
    def check_deadline_compliance(deadline_date: str) -> str:
        """Check compliance with deadline requirements"""
        # Calculate days until deadline and provide reminders
        try:
            deadline = datetime.fromisoformat(deadline_date)
            today = datetime.now()
            days_until = (deadline - today).days

            if days_until < 0:
                return f"⚠️ OVERDUE by {abs(days_until)} days!"
            elif days_until == 0:
                return "⚠️ DUE TODAY!"
            elif days_until <= 3:
                return f"⚠️ URGENT: {days_until} days remaining"
            elif days_until <= 7:
                return f"📅 Due soon: {days_until} days remaining"
            else:
                return f"📅 {days_until} days remaining"

        except Exception:
            return "Unable to calculate deadline"


# Export all helpers
__all__ = [
    'LegalPrompts',
    'ClientConsultationHelper',
    'DocumentDrafter',
    'LegalResearchAssistant',
    'CaseManager',
    'LegalEthicsChecker'
]
