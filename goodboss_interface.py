#!/usr/bin/env python3
"""
Goodboss Interface - Interactive CLI and API for managing storage facilities

This provides a user-friendly interface to interact with Goodboss AI.
"""

import os
import json
import time
from datetime import datetime
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class GoodbossInterface:
    def __init__(self, assistant_id=None, api_key=None):
        """Initialize Goodboss interface"""
        self.api_key = api_key or os.environ.get('OPENAI_API_KEY')
        if not self.api_key:
            raise ValueError("OpenAI API key required. Set OPENAI_API_KEY env var.")
        
        self.client = OpenAI(api_key=self.api_key)
        
        # Load assistant ID from deployment file if not provided
        if not assistant_id:
            try:
                with open('goodboss_deployment.json', 'r') as f:
                    deployment = json.load(f)
                    assistant_id = deployment['assistant_id']
            except FileNotFoundError:
                raise ValueError("No assistant_id provided and no deployment file found. Run deploy_goodboss.py first.")
        
        self.assistant_id = assistant_id
        self.thread_id = None
        self.conversation_history = []
    
    def start_conversation(self):
        """Start a new conversation thread"""
        thread = self.client.beta.threads.create()
        self.thread_id = thread.id
        print(f"🆕 Started new conversation (Thread: {self.thread_id})")
        return thread.id
    
    def send_message(self, message, thread_id=None):
        """Send message to Goodboss and get response"""
        if not thread_id:
            if not self.thread_id:
                self.start_conversation()
            thread_id = self.thread_id
        
        # Add user message to thread
        self.client.beta.threads.messages.create(
            thread_id=thread_id,
            role="user",
            content=message
        )
        
        # Run assistant
        run = self.client.beta.threads.runs.create(
            thread_id=thread_id,
            assistant_id=self.assistant_id
        )
        
        # Wait for completion with status updates
        print("🤔 Goodboss is thinking...", end='', flush=True)
        while run.status in ['queued', 'in_progress']:
            time.sleep(0.5)
            print(".", end='', flush=True)
            run = self.client.beta.threads.runs.retrieve(
                thread_id=thread_id,
                run_id=run.id
            )
        print(" ✅")
        
        # Handle any errors
        if run.status == 'failed':
            print(f"❌ Run failed: {run.last_error}")
            return None
        
        # Get response
        messages = self.client.beta.threads.messages.list(thread_id=thread_id)
        response = messages.data[0].content[0].text.value
        
        # Save to history
        self.conversation_history.append({
            'timestamp': datetime.now().isoformat(),
            'user': message,
            'goodboss': response
        })
        
        return response
    
    def interactive_mode(self):
        """Run interactive CLI"""
        print("\n" + "="*80)
        print("🤖 GOODBOSS - AI District Manager for California Storage Facilities")
        print("="*80)
        print("\nI'm Goodboss, your AI district manager. I make decisions about:")
        print("  • Tenant defaults and payment plans")
        print("  • CA lien sales and auctions")
        print("  • Site management and operations")
        print("  • Staff issues and training")
        print("\nAsk me about any scenario and I'll make the call.\n")
        print("Commands:")
        print("  'quit' or 'exit' - End conversation")
        print("  'history' - Show conversation history")
        print("  'save' - Save conversation to file")
        print("  'new' - Start new conversation")
        print("="*80 + "\n")
        
        self.start_conversation()
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() in ['quit', 'exit']:
                    print("\n👋 Goodboss signing off. Good luck with the facilities!")
                    break
                
                if user_input.lower() == 'history':
                    self._show_history()
                    continue
                
                if user_input.lower() == 'save':
                    self._save_conversation()
                    continue
                
                if user_input.lower() == 'new':
                    self.start_conversation()
                    self.conversation_history = []
                    print("Started fresh conversation.\n")
                    continue
                
                # Send to Goodboss
                response = self.send_message(user_input)
                
                if response:
                    print(f"\n🤖 Goodboss:\n{response}\n")
            
            except KeyboardInterrupt:
                print("\n\n👋 Interrupted. Goodboss signing off.")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}\n")
    
    def _show_history(self):
        """Display conversation history"""
        print("\n" + "="*80)
        print("📜 CONVERSATION HISTORY")
        print("="*80)
        for i, exchange in enumerate(self.conversation_history, 1):
            print(f"\n[{i}] {exchange['timestamp']}")
            print(f"You: {exchange['user']}")
            print(f"Goodboss: {exchange['goodboss'][:200]}...")
        print("="*80 + "\n")
    
    def _save_conversation(self):
        """Save conversation to JSON file"""
        filename = f"goodboss_conversation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w') as f:
            json.dump({
                'thread_id': self.thread_id,
                'conversation': self.conversation_history
            }, f, indent=2)
        print(f"💾 Conversation saved to {filename}\n")


def batch_decision_mode(scenarios_file):
    """Process multiple scenarios from a file"""
    interface = GoodbossInterface()
    
    with open(scenarios_file, 'r') as f:
        scenarios = json.load(f)
    
    results = []
    
    print(f"📋 Processing {len(scenarios)} scenarios...\n")
    
    for i, scenario in enumerate(scenarios, 1):
        print(f"[{i}/{len(scenarios)}] {scenario['title']}")
        
        interface.start_conversation()
        response = interface.send_message(scenario['description'])
        
        results.append({
            'scenario': scenario,
            'goodboss_decision': response,
            'thread_id': interface.thread_id
        })
        
        print(f"✅ Decision made\n")
    
    # Save results
    output_file = f"goodboss_decisions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"💾 All decisions saved to {output_file}")
    return results


# Example scenarios for testing
EXAMPLE_SCENARIOS = [
    {
        "title": "Late Tenant with Hardship",
        "description": """
        Tenant is 35 days late, owes $450. They called saying they lost their job 
        but will have money in 2 weeks. Good tenant for 18 months, never late before.
        What should I do?
        """
    },
    {
        "title": "Auction Proceeds Surplus",
        "description": """
        We just auctioned a unit. Tenant owed $1,200 (6 months rent). 
        The auction brought in $4,500. What do I do with the extra $3,300?
        """
    },
    {
        "title": "Vehicle in Storage Unit",
        "description": """
        Tenant is 60 days late. We opened the unit for inventory and there's a 
        motorcycle inside along with furniture. Can we auction it with everything else?
        """
    },
    {
        "title": "Military Service Member",
        "description": """
        Tenant is 45 days late. We're ready to auction next week. They just emailed 
        saying they're deployed overseas with the Navy. What now?
        """
    },
    {
        "title": "Staff Cut Lock Too Early",
        "description": """
        My site manager cut a lock on a unit that was 20 days late, before sending 
        any notices. Tenant is threatening to sue. What should we do?
        """
    },
    {
        "title": "Tenant Wants Payment Plan",
        "description": """
        Tenant owes $680 (4 months). They want to pay $100/month for 7 months. 
        Should I accept this?
        """
    },
    {
        "title": "Personal Items in Unit",
        "description": """
        We auctioned a unit yesterday. Winner paid and took most stuff, but left behind 
        photo albums and what looks like someone's ashes in an urn. What do we do with these?
        """
    },
    {
        "title": "Suspicious Activity",
        "description": """
        A tenant we auctioned last week is parked outside the gate every day watching 
        the facility. They haven't threatened anyone but it's making staff uncomfortable.
        """
    }
]


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Goodboss Interface')
    parser.add_argument('--mode', choices=['interactive', 'batch', 'examples'], 
                       default='interactive',
                       help='Interface mode')
    parser.add_argument('--scenarios', help='JSON file with scenarios (for batch mode)')
    parser.add_argument('--assistant-id', help='Goodboss assistant ID')
    
    args = parser.parse_args()
    
    if args.mode == 'interactive':
        interface = GoodbossInterface(assistant_id=args.assistant_id)
        interface.interactive_mode()
    
    elif args.mode == 'batch':
        if not args.scenarios:
            print("❌ --scenarios required for batch mode")
            return
        batch_decision_mode(args.scenarios)
    
    elif args.mode == 'examples':
        # Save example scenarios to file
        with open('example_scenarios.json', 'w') as f:
            json.dump(EXAMPLE_SCENARIOS, f, indent=2)
        print("📝 Example scenarios saved to example_scenarios.json")
        print("Run: python goodboss_interface.py --mode batch --scenarios example_scenarios.json")


if __name__ == '__main__':
    main()

