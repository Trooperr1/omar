#!/usr/bin/env python3
"""
AI Voice Agent for Legal Work
Main application file
"""

import os
import sys
import yaml
import speech_recognition as sr
import pyttsx3
from anthropic import Anthropic
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from datetime import datetime
import json

# Load environment variables
load_dotenv()

# Initialize console for rich output
console = Console()


class LegalVoiceAgent:
    """AI Voice Agent specialized for legal work"""

    def __init__(self, config_path="config.yaml"):
        """Initialize the Legal Voice Agent"""
        self.config = self._load_config(config_path)
        self.console = Console()

        # Initialize AI client
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment variables")
        self.ai_client = Anthropic(api_key=api_key)

        # Initialize speech recognition
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

        # Initialize text-to-speech
        self.tts_engine = pyttsx3.init()
        self._configure_tts()

        # Conversation history
        self.conversation_history = []

        # Session info
        self.session_start = datetime.now()
        self.session_id = self.session_start.strftime("%Y%m%d_%H%M%S")

    def _load_config(self, config_path):
        """Load configuration from YAML file"""
        try:
            with open(config_path, 'r') as f:
                return yaml.safe_load(f)
        except FileNotFoundError:
            console.print(f"[yellow]Warning: Config file not found. Using defaults.[/yellow]")
            return self._default_config()

    def _default_config(self):
        """Return default configuration"""
        return {
            'legal_assistant': {
                'name': 'Legal AI Assistant',
                'voice': {'speed': 1.0, 'volume': 0.8},
                'ai_settings': {
                    'model': 'claude-3-5-sonnet-20241022',
                    'temperature': 0.7,
                    'max_tokens': 2000,
                    'system_prompt': 'You are a professional legal AI assistant.'
                }
            }
        }

    def _configure_tts(self):
        """Configure text-to-speech engine"""
        voice_settings = self.config['legal_assistant']['voice']
        self.tts_engine.setProperty('rate', int(voice_settings.get('speed', 1.0) * 150))
        self.tts_engine.setProperty('volume', voice_settings.get('volume', 0.8))

    def listen(self):
        """Listen to user's voice input"""
        console.print("\n[cyan]🎤 Listening... (speak now)[/cyan]")

        with self.microphone as source:
            # Adjust for ambient noise
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            try:
                audio = self.recognizer.listen(source, timeout=10, phrase_time_limit=30)
                console.print("[green]✓ Recording complete, processing...[/green]")

                # Recognize speech using Google Speech Recognition
                text = self.recognizer.recognize_google(audio)
                console.print(f"\n[bold blue]You said:[/bold blue] {text}")
                return text

            except sr.WaitTimeoutError:
                console.print("[yellow]⏱ No speech detected. Please try again.[/yellow]")
                return None
            except sr.UnknownValueError:
                console.print("[yellow]⚠ Could not understand audio. Please try again.[/yellow]")
                return None
            except sr.RequestError as e:
                console.print(f"[red]❌ Error with speech recognition service: {e}[/red]")
                return None

    def speak(self, text):
        """Convert text to speech"""
        console.print(f"\n[bold green]Assistant:[/bold green] {text}\n")
        self.tts_engine.say(text)
        self.tts_engine.runAndWait()

    def get_ai_response(self, user_message):
        """Get response from Claude AI"""
        try:
            # Add user message to history
            self.conversation_history.append({
                "role": "user",
                "content": user_message
            })

            # Get AI settings
            ai_settings = self.config['legal_assistant']['ai_settings']

            # Create message with Claude
            response = self.ai_client.messages.create(
                model=ai_settings['model'],
                max_tokens=ai_settings['max_tokens'],
                temperature=ai_settings['temperature'],
                system=ai_settings['system_prompt'],
                messages=self.conversation_history
            )

            # Extract response text
            assistant_message = response.content[0].text

            # Add to conversation history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })

            return assistant_message

        except Exception as e:
            error_msg = f"Error communicating with AI: {str(e)}"
            console.print(f"[red]{error_msg}[/red]")
            return "I apologize, but I encountered an error. Please try again."

    def process_command(self, command):
        """Process voice commands"""
        command_lower = command.lower().strip()

        # Check for special commands
        if any(word in command_lower for word in ['exit', 'quit', 'goodbye', 'stop']):
            return 'EXIT'

        elif 'save conversation' in command_lower:
            self.save_conversation()
            return 'SAVED'

        elif 'new session' in command_lower or 'clear history' in command_lower:
            self.conversation_history = []
            return 'NEW_SESSION'

        else:
            # Regular conversation
            return None

    def save_conversation(self):
        """Save conversation to file"""
        os.makedirs('logs', exist_ok=True)
        filename = f"logs/conversation_{self.session_id}.json"

        data = {
            'session_id': self.session_id,
            'start_time': self.session_start.isoformat(),
            'end_time': datetime.now().isoformat(),
            'conversation': self.conversation_history
        }

        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)

        console.print(f"[green]✓ Conversation saved to {filename}[/green]")
        self.speak(f"Conversation saved successfully.")

    def run(self):
        """Main run loop for the voice agent"""
        # Welcome message
        welcome_msg = Panel.fit(
            "[bold cyan]AI Legal Voice Assistant[/bold cyan]\n\n"
            "Your AI-powered legal assistant is ready.\n"
            "Speak naturally to ask questions, get legal research help,\n"
            "draft documents, or take case notes.\n\n"
            "[yellow]Commands:[/yellow]\n"
            "- Say 'exit' or 'quit' to end session\n"
            "- Say 'save conversation' to save transcript\n"
            "- Say 'new session' to clear history\n"
            "- Press Enter to start speaking, or type 'text' for text mode",
            title="🎙️ Legal AI Assistant",
            border_style="cyan"
        )
        console.print(welcome_msg)

        # Speak welcome
        self.speak("Hello! I'm your AI legal assistant. How can I help you today?")

        # Main loop
        while True:
            try:
                # Get user input
                mode = Prompt.ask(
                    "\n[cyan]Press Enter to speak, or type 'text' for text mode, 'quit' to exit[/cyan]",
                    default="voice"
                )

                if mode.lower() in ['quit', 'exit', 'q']:
                    break

                # Get user input
                if mode.lower() == 'text':
                    user_input = Prompt.ask("[blue]You[/blue]")
                else:
                    user_input = self.listen()

                if not user_input:
                    continue

                # Process command
                command_result = self.process_command(user_input)

                if command_result == 'EXIT':
                    self.speak("Goodbye! Have a great day.")
                    break
                elif command_result == 'SAVED':
                    continue
                elif command_result == 'NEW_SESSION':
                    self.speak("Starting a new session. Previous conversation cleared.")
                    continue

                # Get AI response
                response = self.get_ai_response(user_input)

                # Speak response
                self.speak(response)

            except KeyboardInterrupt:
                console.print("\n[yellow]Interrupted by user[/yellow]")
                break
            except Exception as e:
                console.print(f"[red]Error: {str(e)}[/red]")
                continue

        # Save conversation before exit
        if self.conversation_history:
            save = Prompt.ask("\nWould you like to save this conversation?", choices=["y", "n"], default="y")
            if save.lower() == 'y':
                self.save_conversation()

        console.print("\n[cyan]Session ended. Thank you for using Legal AI Assistant![/cyan]")


def main():
    """Main entry point"""
    try:
        agent = LegalVoiceAgent()
        agent.run()
    except Exception as e:
        console.print(f"[red]Fatal error: {str(e)}[/red]")
        sys.exit(1)


if __name__ == "__main__":
    main()
