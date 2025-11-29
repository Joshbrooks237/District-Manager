#!/usr/bin/env python3
"""
Deploy Goodboss AI District Manager to OpenAI Assistants API

This script creates and manages the Goodboss AI assistant on OpenAI's platform.
"""

import os
import json
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class GoodbossDeployer:
    def __init__(self, api_key=None):
        """Initialize deployer with OpenAI API key"""
        self.api_key = api_key or os.environ.get('OPENAI_API_KEY')
        if not self.api_key:
            raise ValueError("OpenAI API key required. Set OPENAI_API_KEY env var or pass as argument.")
        
        self.client = OpenAI(api_key=self.api_key)
        self.assistant_id = None
        
    def load_persona(self, persona_path='goodboss_persona.json'):
        """Load Goodboss persona configuration"""
        with open(persona_path, 'r') as f:
            return json.load(f)
    
    def create_assistant(self, persona_path='goodboss_persona.json'):
        """Create Goodboss assistant on OpenAI"""
        persona = self.load_persona(persona_path)
        
        # Upload knowledge base file
        print("📚 Uploading CA storage regulations knowledge base...")
        with open('ca_storage_regulations.md', 'rb') as f:
            knowledge_file = self.client.files.create(
                file=f,
                purpose='assistants'
            )
        print(f"✅ Knowledge base uploaded: {knowledge_file.id}")
        
        # Create vector store for file search
        print("🔍 Creating vector store for file search...")
        vector_store = self.client.beta.vector_stores.create(
            name="Goodboss CA Storage Law Knowledge Base",
            file_ids=[knowledge_file.id]
        )
        print(f"✅ Vector store created: {vector_store.id}")
        
        # Create the assistant
        print("🤖 Creating Goodboss assistant...")
        assistant = self.client.beta.assistants.create(
            name=persona['name'],
            description=persona['description'],
            instructions=persona['instructions'],
            model="gpt-4-turbo-preview",
            tools=[
                {"type": "code_interpreter"},
                {"type": "file_search"}
            ],
            tool_resources={
                "file_search": {
                    "vector_store_ids": [vector_store.id]
                }
            },
            metadata=persona['metadata']
        )
        
        self.assistant_id = assistant.id
        print(f"✅ Goodboss created successfully!")
        print(f"📋 Assistant ID: {assistant.id}")
        print(f"🔗 Vector Store ID: {vector_store.id}")
        
        # Save IDs for future reference
        with open('goodboss_deployment.json', 'w') as f:
            json.dump({
                'assistant_id': assistant.id,
                'vector_store_id': vector_store.id,
                'knowledge_file_id': knowledge_file.id,
                'deployed_at': None  # Will be set by json serializer
            }, f, indent=2)
        
        return assistant
    
    def update_assistant(self, assistant_id, persona_path='goodboss_persona.json'):
        """Update existing Goodboss assistant"""
        persona = self.load_persona(persona_path)
        
        print(f"🔄 Updating assistant {assistant_id}...")
        assistant = self.client.beta.assistants.update(
            assistant_id=assistant_id,
            instructions=persona['instructions'],
            name=persona['name'],
            description=persona['description']
        )
        print("✅ Assistant updated successfully!")
        return assistant
    
    def test_goodboss(self, assistant_id, test_message):
        """Test Goodboss with a sample scenario"""
        print(f"\n🧪 Testing Goodboss...")
        print(f"📝 Test scenario: {test_message}\n")
        
        # Create a thread
        thread = self.client.beta.threads.create()
        
        # Add message
        self.client.beta.threads.messages.create(
            thread_id=thread.id,
            role="user",
            content=test_message
        )
        
        # Run assistant
        run = self.client.beta.threads.runs.create(
            thread_id=thread.id,
            assistant_id=assistant_id
        )
        
        # Wait for completion
        import time
        while run.status in ['queued', 'in_progress']:
            time.sleep(1)
            run = self.client.beta.threads.runs.retrieve(
                thread_id=thread.id,
                run_id=run.id
            )
        
        # Get response
        messages = self.client.beta.threads.messages.list(thread_id=thread.id)
        response = messages.data[0].content[0].text.value
        
        print("🤖 Goodboss response:")
        print("-" * 80)
        print(response)
        print("-" * 80)
        
        return response
    
    def list_assistants(self):
        """List all assistants to find existing Goodboss"""
        assistants = self.client.beta.assistants.list()
        print("📋 Existing assistants:")
        for assistant in assistants.data:
            print(f"  - {assistant.name} ({assistant.id})")
        return assistants.data
    
    def delete_assistant(self, assistant_id):
        """Delete an assistant (use with caution)"""
        print(f"🗑️  Deleting assistant {assistant_id}...")
        self.client.beta.assistants.delete(assistant_id)
        print("✅ Assistant deleted")


def main():
    """Main deployment script"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Deploy Goodboss AI District Manager')
    parser.add_argument('action', choices=['create', 'update', 'test', 'list', 'delete'],
                       help='Action to perform')
    parser.add_argument('--assistant-id', help='Assistant ID (for update/test/delete)')
    parser.add_argument('--test-message', help='Test message for Goodboss')
    
    args = parser.parse_args()
    
    deployer = GoodbossDeployer()
    
    if args.action == 'create':
        assistant = deployer.create_assistant()
        print("\n🎉 Goodboss is ready! Use the assistant ID above to interact with it.")
        
        # Run a test
        test_scenario = """
        I have a tenant who is 35 days late on rent. They owe $480 total. 
        They just called and said they lost their job but will have money in 2 weeks.
        They've been a good tenant for 18 months, never late before. 
        What should I do?
        """
        deployer.test_goodboss(assistant.id, test_scenario)
    
    elif args.action == 'update':
        if not args.assistant_id:
            print("❌ --assistant-id required for update")
            return
        deployer.update_assistant(args.assistant_id)
    
    elif args.action == 'test':
        if not args.assistant_id:
            print("❌ --assistant-id required for test")
            return
        if not args.test_message:
            args.test_message = "A tenant is 15 days late. What do I do?"
        deployer.test_goodboss(args.assistant_id, args.test_message)
    
    elif args.action == 'list':
        deployer.list_assistants()
    
    elif args.action == 'delete':
        if not args.assistant_id:
            print("❌ --assistant-id required for delete")
            return
        confirm = input(f"⚠️  Really delete {args.assistant_id}? (yes/no): ")
        if confirm.lower() == 'yes':
            deployer.delete_assistant(args.assistant_id)


if __name__ == '__main__':
    main()

