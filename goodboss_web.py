#!/usr/bin/env python3
"""
Goodboss Web Interface - Browser-based access to AI District Manager

Run this to access Goodboss through your web browser.
"""

import os
import json
import time
from datetime import datetime
from flask import Flask, render_template, request, jsonify, session
from openai import OpenAI
from dotenv import load_dotenv
import secrets

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Initialize OpenAI client
client = OpenAI(api_key=os.environ.get('OPENAI_API_KEY'))

# Load assistant ID
def load_assistant_id():
    try:
        with open('goodboss_deployment.json', 'r') as f:
            deployment = json.load(f)
            return deployment['assistant_id']
    except FileNotFoundError:
        return None

ASSISTANT_ID = load_assistant_id()


@app.route('/')
def index():
    """Main page"""
    if not ASSISTANT_ID:
        return render_template('setup_required.html')
    return render_template('index.html')


@app.route('/api/start_conversation', methods=['POST'])
def start_conversation():
    """Start a new conversation thread"""
    thread = client.beta.threads.create()
    session['thread_id'] = thread.id
    session['conversation'] = []
    return jsonify({'thread_id': thread.id, 'status': 'started'})


@app.route('/api/send_message', methods=['POST'])
def send_message():
    """Send message to Goodboss"""
    data = request.json
    message = data.get('message', '')
    
    if not message:
        return jsonify({'error': 'No message provided'}), 400
    
    # Get or create thread
    thread_id = session.get('thread_id')
    if not thread_id:
        thread = client.beta.threads.create()
        thread_id = thread.id
        session['thread_id'] = thread_id
        session['conversation'] = []
    
    # Add user message
    client.beta.threads.messages.create(
        thread_id=thread_id,
        role="user",
        content=message
    )
    
    # Run assistant
    run = client.beta.threads.runs.create(
        thread_id=thread_id,
        assistant_id=ASSISTANT_ID
    )
    
    # Wait for completion
    max_wait = 60  # seconds
    start_time = time.time()
    
    while run.status in ['queued', 'in_progress']:
        if time.time() - start_time > max_wait:
            return jsonify({'error': 'Request timeout'}), 408
        
        time.sleep(0.5)
        run = client.beta.threads.runs.retrieve(
            thread_id=thread_id,
            run_id=run.id
        )
    
    if run.status == 'failed':
        return jsonify({'error': f'Run failed: {run.last_error}'}), 500
    
    # Get response
    messages = client.beta.threads.messages.list(thread_id=thread_id)
    response = messages.data[0].content[0].text.value
    
    # Save to session
    if 'conversation' not in session:
        session['conversation'] = []
    
    session['conversation'].append({
        'timestamp': datetime.now().isoformat(),
        'user': message,
        'goodboss': response
    })
    session.modified = True
    
    return jsonify({
        'response': response,
        'timestamp': datetime.now().isoformat()
    })


@app.route('/api/history', methods=['GET'])
def get_history():
    """Get conversation history"""
    return jsonify({
        'conversation': session.get('conversation', []),
        'thread_id': session.get('thread_id')
    })


@app.route('/api/clear', methods=['POST'])
def clear_conversation():
    """Clear conversation history"""
    session.pop('thread_id', None)
    session.pop('conversation', None)
    return jsonify({'status': 'cleared'})


@app.route('/api/save', methods=['POST'])
def save_conversation():
    """Save conversation to file"""
    conversation = session.get('conversation', [])
    thread_id = session.get('thread_id')
    
    filename = f"goodboss_web_conversation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    with open(filename, 'w') as f:
        json.dump({
            'thread_id': thread_id,
            'conversation': conversation,
            'saved_at': datetime.now().isoformat()
        }, f, indent=2)
    
    return jsonify({
        'status': 'saved',
        'filename': filename,
        'message_count': len(conversation)
    })


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'assistant_configured': ASSISTANT_ID is not None,
        'assistant_id': ASSISTANT_ID
    })


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5555))
    
    print("\n" + "="*80)
    print("🤖 GOODBOSS WEB INTERFACE")
    print("="*80)
    
    if ASSISTANT_ID:
        print(f"✅ Assistant configured: {ASSISTANT_ID}")
        print(f"\n🌐 Open your browser to: http://localhost:{port}")
        print(f"\n💡 Ask Goodboss about any storage facility scenario")
        print(f"   Example: 'Tenant is 30 days late, owes $450. What do I do?'")
    else:
        print("⚠️  No assistant deployed yet!")
        print(f"\n🌐 Open browser to: http://localhost:{port}")
        print("   Then follow setup instructions")
    
    print("\n📋 Endpoints:")
    print(f"   - http://localhost:{port}/           Main interface")
    print(f"   - http://localhost:{port}/health     Health check")
    print("\n⌨️  Press Ctrl+C to stop")
    print("="*80 + "\n")
    
    app.run(host='0.0.0.0', port=port, debug=True)

