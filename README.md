# 🎙️ AI Voice Agent for Legal Work

A professional AI-powered voice assistant designed specifically for lawyers and legal professionals. This intelligent agent combines speech recognition, natural language processing, and legal expertise to help with daily legal tasks.

## ✨ Features

### Core Capabilities
- 🎤 **Voice Interaction**: Natural speech-to-text and text-to-speech
- 🤖 **AI-Powered**: Uses Claude AI for intelligent legal assistance
- 📝 **Conversation Logging**: Save and review all interactions
- ⚖️ **Legal Specialization**: Tailored for legal professional work

### Legal-Specific Features
- **Client Consultation Assistance**: Structured note-taking and fact extraction
- **Legal Research**: Case law, statutes, and regulation research
- **Document Drafting**: Templates for contracts, motions, letters, and more
- **Case Analysis**: Legal issue identification and strategy development
- **Contract Review**: Identify key terms and potential issues
- **Deadline Management**: Track important dates and deadlines
- **Ethics Reminders**: Professional responsibility guidelines

### Supported Practice Areas
- General Practice
- Corporate Law
- Criminal Law
- Family Law
- Immigration Law
- Real Estate Law
- Intellectual Property Law

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Microphone for voice input
- Anthropic API key (Claude AI)
- Optional: OpenAI API key for enhanced features

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Trooperr1/omar.git
cd omar
```

2. **Create a virtual environment**
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
cp .env.example .env
```

Edit `.env` and add your API keys:
```env
ANTHROPIC_API_KEY=your_anthropic_api_key_here
OPENAI_API_KEY=your_openai_api_key_here  # Optional
```

5. **Run the voice agent**
```bash
python voice_agent.py
```

## 📖 Usage

### Basic Operation

1. **Start the agent**: Run `python voice_agent.py`
2. **Choose input mode**: Press Enter for voice or type 'text' for text mode
3. **Speak or type your request**: Ask questions, request research, or draft documents
4. **Get AI assistance**: Receive intelligent responses tailored to legal work

### Voice Commands

- **"Exit"** or **"Quit"**: End the session
- **"Save conversation"**: Save the current conversation transcript
- **"New session"**: Clear history and start fresh

### Example Interactions

#### Client Consultation
```
You: "Help me take notes for a client consultation about a contract dispute"
Assistant: "I'll help you structure the consultation notes. Please tell me about
           the situation, and I'll extract key facts, legal issues, and action items."
```

#### Legal Research
```
You: "Research the statute of limitations for breach of contract in California"
Assistant: "In California, the statute of limitations for breach of contract is
           generally 4 years for written contracts under CCP § 337, and 2 years
           for oral contracts under CCP § 339..."
```

#### Document Drafting
```
You: "Draft a demand letter for unpaid invoice"
Assistant: "I'll help you draft a professional demand letter. Please provide
           the client information, amount owed, and key facts..."
```

## ⚙️ Configuration

### Edit `config.yaml`

```yaml
legal_assistant:
  specialization: "General Legal Practice"  # or specific practice area

  voice:
    speed: 1.0      # Speech speed (0.5 - 2.0)
    volume: 0.8     # Volume level (0.0 - 1.0)

  ai_settings:
    model: "claude-3-5-sonnet-20241022"
    temperature: 0.7  # Creativity (0.0 - 1.0)
    max_tokens: 2000  # Response length
```

### Customize Practice Area

Set your specialization in `.env`:
```env
LEGAL_PRACTICE_AREA=corporate
```

Options: `general`, `corporate`, `criminal`, `family`, `immigration`, `real_estate`, `intellectual_property`

## 📁 Project Structure

```
omar/
├── voice_agent.py          # Main application
├── legal_modules.py        # Legal-specific utilities
├── requirements.txt        # Python dependencies
├── config.yaml            # Configuration file
├── .env.example           # Environment template
├── README.md              # Documentation
├── logs/                  # Conversation logs
├── consultations/         # Client consultation notes
└── cases/                 # Case management files
```

## 🎯 Use Cases

### 1. Client Consultations
Record and structure client meetings with automatic extraction of:
- Key facts and timeline
- Legal issues identified
- Potential claims or defenses
- Action items and next steps
- Important deadlines

### 2. Legal Research
Get assistance with:
- Case law research
- Statute and regulation lookup
- Legal precedent analysis
- Jurisdiction-specific research
- Recent developments and trends

### 3. Document Preparation
Draft various legal documents:
- Demand letters
- Contracts and agreements
- Legal memoranda
- Motions and briefs
- Complaints
- Interrogatories

### 4. Case Management
Manage your cases efficiently:
- Track deadlines and key dates
- Organize case notes
- Monitor task completion
- Document management
- Case strategy development

## 🔒 Privacy & Ethics

### Important Reminders

⚠️ **Attorney-Client Privilege**: All conversations should be treated as confidential legal work product.

⚠️ **Professional Responsibility**: This tool assists licensed attorneys in their work and does not provide legal advice directly to clients.

⚠️ **Verification Required**: Always verify critical legal information, citations, and deadlines independently.

⚠️ **Data Security**:
- Store API keys securely
- Conversation logs contain sensitive information
- Consider encryption for stored data
- Follow your jurisdiction's data protection rules

## 🛠️ Troubleshooting

### Microphone Issues
```bash
# List available microphones
python -c "import speech_recognition as sr; print(sr.Microphone.list_microphone_names())"
```

Set the correct device in `.env`:
```env
AUDIO_DEVICE_INDEX=1
```

### API Errors
- Verify API keys in `.env` file
- Check API quota and billing
- Ensure internet connection is stable

### Voice Recognition Issues
- Speak clearly and at moderate pace
- Reduce background noise
- Adjust microphone sensitivity
- Use text mode as alternative

## 📝 Development

### Adding New Features

Extend `legal_modules.py` to add:
- New document templates
- Additional practice areas
- Custom legal workflows
- Enhanced research capabilities

### Customizing Prompts

Edit `LegalPrompts` class in `legal_modules.py` to:
- Modify AI behavior
- Add specialized knowledge
- Customize for your practice
- Add jurisdiction-specific information

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is provided as-is for legal professionals to assist with their work.

## ⚖️ Disclaimer

This AI voice agent is a tool to assist licensed attorneys and legal professionals in their work. It does not:
- Provide legal advice to clients
- Replace professional judgment
- Guarantee accuracy of all information
- Create an attorney-client relationship

Always verify important legal information and exercise professional judgment in all legal matters.

## 🆘 Support

For issues or questions:
- Open an issue on GitHub
- Review documentation in this README
- Check configuration files for customization options

## 🎓 Getting Started Guide

### First Time Setup (5 minutes)

1. **Get API Key**: Sign up at [Anthropic](https://console.anthropic.com/) for Claude AI access
2. **Install**: Follow installation steps above
3. **Configure**: Set your API key in `.env` file
4. **Test**: Run `python voice_agent.py` and say "Hello"
5. **Explore**: Try different commands and features

### Best Practices

✅ **DO:**
- Test microphone before important sessions
- Save conversations for record-keeping
- Verify critical legal information
- Customize prompts for your practice area
- Keep API keys secure

❌ **DON'T:**
- Share API keys or credentials
- Rely solely on AI for critical decisions
- Store sensitive client data without encryption
- Use for direct client legal advice
- Forget to verify AI-generated content

## 🚀 Advanced Features

### Batch Document Processing
Create multiple documents from templates with custom data.

### Case Timeline Generation
Automatically generate chronologies from case facts.

### Legal Citation Formatting
Format citations according to Bluebook or local rules.

### Custom Knowledge Base
Add firm-specific information and precedents.

---

**Made for legal professionals, by understanding their needs.** 🎯

For updates and more information, visit the [GitHub repository](https://github.com/Trooperr1/omar).
