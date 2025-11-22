# Usage Examples

This document provides practical examples of how to use the AI Legal Voice Agent for various legal tasks.

## 🎯 Common Legal Tasks

### 1. Client Consultation Note-Taking

**Voice Command:**
> "Help me take notes for a client consultation about a contract dispute"

**Agent Response:**
> "I'll help you structure the consultation notes. Please describe the situation."

**You say:**
> "Client John Smith entered a services agreement with ABC Corp on January 15, 2024.
> ABC Corp failed to pay the final invoice of $50,000 due March 1st.
> Client has sent two demand letters with no response."

**Agent extracts:**
- Client: John Smith
- Opposing Party: ABC Corp
- Legal Issue: Breach of Contract
- Key Date: January 15, 2024 (contract date)
- Key Date: March 1, 2024 (payment due)
- Amount: $50,000
- Actions Taken: Two demand letters sent
- Next Steps: Recommend filing complaint

---

### 2. Legal Research

**Voice Command:**
> "Research the statute of limitations for breach of contract in California"

**Agent Response:**
Provides comprehensive research including:
- Relevant statutes (CCP § 337, § 339)
- Key case law
- Different timelines for written vs. oral contracts
- Tolling provisions
- Practical implications

**Follow-up:**
> "What about construction contracts specifically?"

**Agent Response:**
Focuses on construction-specific statutes and precedents.

---

### 3. Document Drafting

#### Demand Letter

**Voice Command:**
> "Draft a demand letter for unpaid invoice"

**Agent asks for:**
- Client information
- Debtor information
- Amount owed
- Invoice details
- Services provided
- Previous demands made
- Deadline for payment

**Agent drafts:**
Professional demand letter with proper legal language, citations to contract, and clear payment deadline.

#### Contract Review

**Voice Command:**
> "Review this employment agreement and identify any problematic clauses"

**Agent analyzes:**
- Non-compete provisions
- Intellectual property assignments
- Termination clauses
- Arbitration agreements
- Confidentiality requirements
- Compensation terms

**Agent provides:**
- List of concerning provisions
- Suggested modifications
- Legal standards and precedents
- Negotiation strategy

---

### 4. Case Analysis

**Voice Command:**
> "Analyze this personal injury case: Client injured in slip and fall at grocery store"

**Agent provides:**
- Legal issues: Premises liability, negligence
- Elements to prove
- Potential defenses
- Evidence needed
- Comparable case values
- Litigation strategy
- Settlement considerations

---

### 5. Motion Drafting

**Voice Command:**
> "Help me draft a motion to compel discovery"

**Agent assists with:**
- Proper formatting and caption
- Statement of facts
- Legal argument with citations
- Meet and confer requirements
- Supporting evidence
- Proposed order

---

## 💼 Practice Area Specific Examples

### Corporate Law

**Scenario: M&A Transaction**
```
You: "I need help with due diligence checklist for acquiring a tech startup"

Agent: Provides comprehensive checklist covering:
- Corporate structure and governance
- Intellectual property portfolio
- Employment agreements and benefits
- Material contracts and liabilities
- Regulatory compliance
- Financial statements
- Litigation and disputes
```

### Criminal Law

**Scenario: Motion to Suppress**
```
You: "Draft a motion to suppress evidence from warrantless search of vehicle"

Agent: Structures motion with:
- Fourth Amendment standards
- Automobile exception analysis
- Warrantless search requirements
- Relevant case law (Terry, Arizona v. Gant, etc.)
- Factual argument
- Legal conclusions
```

### Family Law

**Scenario: Custody Agreement**
```
You: "Help draft a parenting plan for joint custody"

Agent: Creates plan including:
- Physical custody schedule
- Legal custody provisions
- Holiday and vacation time
- Decision-making authority
- Communication protocols
- Modification procedures
```

### Immigration Law

**Scenario: Visa Application**
```
You: "Advise on H-1B visa requirements for software engineer"

Agent: Explains:
- Specialty occupation requirements
- Educational qualifications
- Prevailing wage determination
- Labor Condition Application
- Cap considerations
- Timeline and procedures
```

---

## 🎙️ Voice Command Tips

### Effective Commands

✅ **Good:**
- "Research the best interests of the child standard in custody cases"
- "Draft a settlement demand letter for $100,000 personal injury claim"
- "Analyze the enforceability of this non-compete agreement"

❌ **Too Vague:**
- "Tell me about contracts"
- "Help with my case"
- "What should I do?"

### Getting Better Results

1. **Be Specific:**
   - Include jurisdiction when relevant
   - Specify the legal area or issue
   - Provide key facts

2. **Break Down Complex Tasks:**
   - Instead of "prepare for trial," try:
   - "Draft voir dire questions"
   - "Prepare opening statement outline"
   - "List anticipated evidentiary issues"

3. **Use Follow-ups:**
   - Initial: "Research adverse possession in Texas"
   - Follow-up: "What about commercial property specifically?"
   - Follow-up: "Give me a case example"

---

## 📝 Conversation Management

### Save Important Consultations

```
You: [After detailed client consultation]
You: "Save conversation"

Agent: "Conversation saved to logs/conversation_20240115_143022.json"
```

### Start Fresh Session

```
You: "New session"

Agent: "Starting a new session. Previous conversation cleared."
```

### Review Past Conversations

Saved conversations are stored in JSON format in the `logs/` directory:
```json
{
  "session_id": "20240115_143022",
  "start_time": "2024-01-15T14:30:22",
  "conversation": [
    {
      "role": "user",
      "content": "Help me with a contract dispute"
    },
    {
      "role": "assistant",
      "content": "I'd be happy to help..."
    }
  ]
}
```

---

## 🔧 Customization Examples

### Set Practice Area Specialization

Edit `.env`:
```env
LEGAL_PRACTICE_AREA=corporate
```

Now the agent is optimized for corporate law tasks.

### Adjust Response Style

Edit `config.yaml`:
```yaml
ai_settings:
  temperature: 0.3  # More conservative, precise
  # or
  temperature: 0.9  # More creative, expansive
```

---

## 📊 Sample Workflow: New Client Intake

**Step 1: Initial Consultation**
```
You: "Help me with new client intake for potential litigation"
Agent: Provides structured intake questions
```

**Step 2: Conflict Check**
```
You: "Check if there are any conflicts with representing [party name] against [opposing party]"
Agent: Reminds of conflict check procedures and considerations
```

**Step 3: Engagement Letter**
```
You: "Draft engagement letter for hourly representation in commercial litigation"
Agent: Creates professional engagement letter with all required terms
```

**Step 4: Case Setup**
```
You: "Create case file structure and initial action items"
Agent: Suggests organization system and critical first steps
```

**Step 5: Save Notes**
```
You: "Save conversation"
Agent: Saves complete intake record
```

---

## 🎓 Learning from the Agent

### Ask for Explanations

```
You: "Explain the business judgment rule"
Agent: Provides clear explanation with examples

You: "Give me a case example"
Agent: Cites relevant precedent

You: "How does this apply to my client's situation?"
Agent: Applies principle to specific facts
```

### Stay Current

```
You: "What are recent developments in GDPR compliance?"
Agent: Discusses current trends and recent cases
```

---

## 💡 Pro Tips

1. **Use Context:** The agent remembers conversation history
   - Build on previous questions
   - Reference earlier points
   - Develop complex analysis progressively

2. **Be Conversational:** Natural speech works best
   - "What about X?" is fine
   - "Tell me more" works
   - "Explain that differently" helps clarify

3. **Verify Critical Info:** Always confirm:
   - Deadlines and statutes of limitations
   - Case citations
   - Jurisdictional requirements
   - Recent law changes

4. **Combine with Research:** Use agent to:
   - Get started on research
   - Generate search terms
   - Organize findings
   - Then verify with primary sources

---

For more examples and use cases, run the agent and experiment with different commands!
