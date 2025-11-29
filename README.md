# 🤖 Goodboss - AI District Manager for California Storage Facilities

Goodboss is an AI-powered district manager that makes real management decisions for self-storage facilities in California. Unlike human managers, Goodboss has perfect knowledge of California storage law, never misses deadlines, and applies rules consistently without bias.

## Why Goodboss?

**Better than human managers because:**
- 📚 Perfect memory of all CA Business & Professions Code §21700-21716
- ⏰ Never misses lien sale deadlines
- ⚖️ Consistent decision-making (no favoritism or bad days)
- 🎯 Data-driven choices backed by legal compliance
- 💰 Reduces liability from procedural errors
- 🚀 Available 24/7, never takes vacation

## What Goodboss Decides

✅ **Tenant default management** - When to send notices, offer payment plans, or proceed to auction  
✅ **CA lien sales** - Full compliance with notice requirements, advertising, auction execution  
✅ **Surplus proceeds** - Proper handling and escheatment  
✅ **Special cases** - Vehicles, military service members, personal items, prohibited items  
✅ **Site operations** - Security, maintenance priorities, pricing decisions  
✅ **Staff issues** - Performance problems, training priorities (recommends hire/fire)  

## Setup

### 1. Install Dependencies

```bash
pip install openai python-dotenv
```

### 2. Set Your API Key

Your OpenAI API key is already in `.env` - you're ready to go!

### 3. Deploy Goodboss

```bash
python deploy_goodboss.py create
```

This will:
- Upload the CA storage law knowledge base
- Create the Goodboss AI assistant on OpenAI
- Run a test scenario
- Save the assistant ID for future use

### 4. Start Using Goodboss

**Interactive mode (recommended):**
```bash
python goodboss_interface.py --mode interactive
```

**Batch processing:**
```bash
python goodboss_interface.py --mode examples  # Creates example scenarios
python goodboss_interface.py --mode batch --scenarios example_scenarios.json
```

## Example Interaction

```
You: Tenant is 35 days late, owes $450. They lost their job but will have 
     money in 2 weeks. Good tenant for 18 months. What do I do?

🤖 Goodboss:
We're offering a one-time payment plan: $225 due within 5 days, remaining 
$225 due in 14 days, with a signed payment agreement. 

Reasoning: 18 months of good history earns them one chance. The upfront 
payment shows commitment. If they accept and pay the first installment, 
we pause the lien process. If they decline or miss the first payment, we 
send the preliminary lien notice immediately (they're already past the 
14-day default threshold).

Next steps:
1. Email payment plan agreement today
2. Set calendar reminder for Day 5 (first payment due)
3. If paid, set reminder for Day 19 (second payment due)
4. If not paid by Day 5, send preliminary lien notice via certified + 
   regular mail immediately
```

## Files Included

- **goodboss_persona.json** - Complete AI personality and decision-making framework
- **ca_storage_regulations.md** - Full CA storage law knowledge base (§21700-21716)
- **LEASE_BEST_PRACTICES.md** - Critical guide: It's all about the wording of the lease!
- **deploy_goodboss.py** - Deployment script for OpenAI
- **goodboss_interface.py** - Interactive CLI and batch processing
- **.env** - Your OpenAI API key (NEVER commit this!)
- **.gitignore** - Protects your API key and sensitive data

**Remember:** Goodboss makes better decisions when you tell it what your lease says!

## California Law Coverage

Goodboss knows:
- ✅ CA Business & Professions Code §21700-21716 (Self-Service Storage Facility Act)
- ✅ 2024 legislative updates (online auction advertising)
- ✅ DMV lien sale process for vehicles
- ✅ SCRA (military service member protections)
- ✅ Hazmat handling, firearms, personal items
- ✅ Surplus proceeds and escheatment
- ✅ Tenant rights (right to cure, declaration of opposition)

## Security Notes

⚠️ **IMPORTANT:** 
- Never commit `.env` to git (it's in `.gitignore`)
- Your API key is like a password - keep it secret
- Rotate your key if you suspect it's been exposed
- Usage costs will be charged to your OpenAI account

## Customization

Want to adjust Goodboss's personality or add more regulations?

1. Edit `goodboss_persona.json` (decision-making style)
2. Edit `ca_storage_regulations.md` (legal knowledge)
3. Run: `python deploy_goodboss.py update --assistant-id YOUR_ID`

## Support

If Goodboss makes a decision you disagree with, it's probably because:
1. CA law requires it (Goodboss follows the law exactly)
2. You have company policy that differs (you can add that to the persona)
3. Edge case not covered (document it and update the knowledge base)

## Philosophy

**Goodboss is not an advisor. Goodboss is a manager.**

When you ask a question, Goodboss makes the call and tells you what to do. No "you could consider..." - just "Here's what we're doing and why."

That's what makes Goodboss better than humans who overthink or need approval for every decision.

---

**Built for storage facility operators tired of human managers who ignore them.** 🏢🤖

