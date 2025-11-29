# 🚀 Goodboss Quick Start Guide

## 30-Second Setup

```bash
cd /Users/jimbeam/goodboss

# Create virtual environment (first time only)
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Deploy Goodboss
python3 deploy_goodboss.py create

# Start talking to your AI boss
python3 goodboss_interface.py --mode interactive
```

**Even easier:** Just run `./quickstart.sh` and it does everything!

That's it! 🎉

---

## What Just Happened?

1. **Uploaded CA storage law** - 21,000 words of California Business & Professions Code §21700-21716
2. **Created Goodboss AI** - Trained on regulations + decision-making framework
3. **Connected to OpenAI** - Using your API key from `.env`
4. **Ready to make decisions** - About tenants, auctions, operations

---

## Example Conversation

```
You: Tenant is 30 days late and owes $450. What should I do?

Goodboss: 
Since the tenant is past the 14-day default threshold, we're sending 
the preliminary lien notice today via certified mail + regular mail to 
their last known address.

The notice will state:
- Amount owed: $450 (itemized as [rent breakdown])
- 14-day deadline to pay
- Warning that we may deny access and sell contents

If they pay within 14 days, we stop the process. If not, we proceed 
to lien sale notice.

Next steps:
1. Prepare notice with exact language from §21703
2. Send certified + regular mail today
3. Document mailing in their file
4. Set calendar reminder for Day 14
5. Disable their gate code (legally allowed after notice sent per §21704)
```

---

## Test Scenarios Included

Run these to see Goodboss in action:

```bash
# Generate example scenarios
python3 goodboss_interface.py --mode examples

# Process all scenarios and save decisions
python3 goodboss_interface.py --mode batch --scenarios example_scenarios.json
```

Includes:
- ✅ Late tenant with hardship
- ✅ Auction surplus proceeds
- ✅ Vehicle in storage unit
- ✅ Military service member
- ✅ Staff cut lock too early (legal crisis!)
- ✅ Payment plan negotiation
- ✅ Personal items handling
- ✅ Suspicious ex-tenant

---

## Why This Works Better Than Humans

| Human Manager | Goodboss AI |
|--------------|-------------|
| Forgets lien deadlines | Never misses a deadline |
| Inconsistent decisions | Applies rules uniformly |
| Doesn't know all CA codes | Perfect memory of §21700-21716 |
| Gets emotional | Objective and fair |
| Needs approval for decisions | Makes the call immediately |
| Works 9-5 | Available 24/7 |
| Costs $60K-80K/year + benefits | Costs ~$50-100/month in API fees |

---

## Your API Key is Safe

✅ Stored in `.env` (not committed to git)  
✅ Protected by `.gitignore`  
✅ Only used for OpenAI API calls  
✅ Never shared or transmitted elsewhere  

**Cost estimate:** ~$0.01-0.05 per conversation with Goodboss

---

## File Structure

```
/Users/jimbeam/goodboss/
├── .env                          ← Your API key (SECRET!)
├── .env.example                  ← Template
├── .gitignore                    ← Protects your secrets
├── README.md                     ← Full documentation
├── QUICKSTART.md                 ← This file
├── requirements.txt              ← Python dependencies
├── quickstart.sh                 ← Automated setup script
├── goodboss_persona.json         ← AI personality & decision framework
├── ca_storage_regulations.md     ← 21KB of CA law
├── deploy_goodboss.py            ← Deployment script
├── goodboss_interface.py         ← Interactive CLI
└── (generated files)
    ├── goodboss_deployment.json  ← Assistant ID after deployment
    ├── example_scenarios.json    ← Test cases
    └── goodboss_conversation_*.json ← Saved conversations
```

---

## Commands Cheat Sheet

### Deploy or Update
```bash
python3 deploy_goodboss.py create          # First-time deployment
python3 deploy_goodboss.py update --assistant-id <ID>  # Update existing
python3 deploy_goodboss.py list            # Show all assistants
```

### Interactive Mode (Recommended)
```bash
python3 goodboss_interface.py --mode interactive

# Commands while in interactive mode:
#   history - Show conversation history
#   save    - Save conversation to JSON
#   new     - Start fresh conversation
#   quit    - Exit
```

### Batch Processing
```bash
python3 goodboss_interface.py --mode examples  # Generate test scenarios
python3 goodboss_interface.py --mode batch --scenarios example_scenarios.json
```

### Or Just Use the Easy Button
```bash
./quickstart.sh
```

---

## Typical Usage Pattern

### Morning Routine
```bash
python3 goodboss_interface.py --mode interactive

You: I have 3 tenants who are 15+ days late. 
     Unit 101: $280 owed, 22 days late
     Unit 205: $150 owed, 16 days late  
     Unit 318: $410 owed, 45 days late
     What should I do with each?

# Goodboss gives specific action plan for each unit
```

### During Crisis
```bash
You: My site manager just cut a lock without sending notices. 
     The tenant found out and is threatening to sue. Help!

# Goodboss explains the legal exposure and remediation steps
```

### Policy Questions
```bash
You: Can we add a $50 "auction processing fee" to tenant debt 
     before the lien sale?

# Goodboss cites §21708 and tells you if it's legal
```

---

## Customization

Want to add your company's specific policies?

1. Edit `goodboss_persona.json`
2. Add your rules to the `instructions` field
3. Run: `python3 deploy_goodboss.py update --assistant-id <YOUR_ID>`

Example additions:
- "Always offer payment plan to tenants over 65 years old"
- "For units over $200/month, get regional manager approval before auction"
- "Never auction during December holidays"

---

## Troubleshooting

**"No module named 'openai'"**
```bash
pip install -r requirements.txt
```

**"OpenAI API key required"**
- Check that `.env` file exists
- Make sure it has: `OPENAI_API_KEY=sk-proj-...`

**"Assistant not found"**
```bash
python3 deploy_goodboss.py list  # Find your assistant ID
# Or just create a new one:
python3 deploy_goodboss.py create
```

**"Rate limit exceeded"**
- You're making too many API calls too fast
- Wait 60 seconds and try again
- Consider upgrading your OpenAI tier

---

## What's Next?

1. **Test it:** Run through the example scenarios
2. **Use it:** Start managing real default situations
3. **Trust it:** Goodboss knows CA law better than any human
4. **Iterate:** Add your company policies to make it perfect for you

---

## Support & Feedback

Goodboss is trained on California law as of November 2025. If:
- CA legislature changes storage laws → Update `ca_storage_regulations.md`
- You find an edge case → Document it and update the persona
- You want to add more states → Expand the knowledge base

---

**Remember:** Goodboss is not a suggestion engine. Goodboss is THE BOSS. When you ask a question, expect a decision, not options. That's the whole point. 🤖💼

