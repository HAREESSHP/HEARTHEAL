# Google Gemini AI Setup Guide 🤖

## Overview

HeartHeal uses **Google Gemini AI** (formerly Bard) for the 24/7 AI chatbot feature. Gemini provides compassionate, intelligent responses to support users' mental wellness.

---

## Why Gemini?

✅ **Free tier available** - Generous free quota  
✅ **Fast responses** - Quick generation times  
✅ **Multilingual** - Supports multiple languages  
✅ **Safe & responsible** - Built-in safety filters  
✅ **Easy to use** - Simple API integration  
✅ **No credit card required** - For free tier  

---

## Step 1: Get Your Gemini API Key

### 1. Visit Google AI Studio
Go to: https://makersuite.google.com/app/apikey

### 2. Sign In
- Sign in with your Google account
- Accept the terms of service

### 3. Create API Key
- Click **"Get API Key"** or **"Create API Key"**
- Select **"Create API key in new project"** (or use existing project)
- Copy your API key (starts with `AIza...`)

**⚠️ Important**: Keep your API key secret! Don't share it publicly.

---

## Step 2: Add API Key to HeartHeal

### Option A: Using .env file (Recommended)

1. Open or create `.env` file in the project root:
```bash
copy .env.example .env
```

2. Add your Gemini API key:
```env
GEMINI_API_KEY=AIzaSyYourActualAPIKeyHere
```

### Option B: Set Environment Variable

**Windows (PowerShell):**
```powershell
$env:GEMINI_API_KEY="AIzaSyYourActualAPIKeyHere"
```

**Windows (Command Prompt):**
```cmd
set GEMINI_API_KEY=AIzaSyYourActualAPIKeyHere
```

**Mac/Linux:**
```bash
export GEMINI_API_KEY="AIzaSyYourActualAPIKeyHere"
```

---

## Step 3: Install Dependencies

```bash
pip install google-generativeai==0.3.2
```

Or install all dependencies:
```bash
pip install -r requirements.txt
```

---

## Step 4: Test the Integration

### Start the Application
```bash
python app.py
```

### Test the AI Chatbot

**Method 1: Using the Web Interface**
1. Open http://localhost:5000
2. Login/Register
3. Go to `/ai-chatbot` page
4. Start chatting!

**Method 2: Using API**
```bash
curl -X POST http://localhost:5000/api/ai/chat \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "I am feeling anxious today"
  }'
```

**Method 3: Check Status**
```bash
curl http://localhost:5000/api/ai/status \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

Response should show:
```json
{
  "enabled": true,
  "message": "AI chatbot is available"
}
```

---

## Gemini API Limits

### Free Tier
- **60 requests per minute**
- **1,500 requests per day**
- **1 million tokens per month**

This is **more than enough** for most applications!

### If You Need More
- Upgrade to paid tier at: https://ai.google.dev/pricing
- Pay-as-you-go pricing available

---

## Features Powered by Gemini

### 1. **24/7 AI Support**
- Empathetic conversations
- Mental health guidance
- Coping strategies
- Crisis detection

### 2. **Context-Aware**
- Remembers conversation history
- Personalized responses
- Maintains conversation flow

### 3. **Safety Features**
- Built-in content filtering
- Crisis intervention
- Responsible AI responses

---

## Fallback Mode

**Don't have an API key?** No problem!

HeartHeal works **without** Gemini API key by using:
- Rule-based responses
- Pre-programmed support messages
- Crisis detection still works
- Basic conversation flow

To use fallback mode, simply don't set `GEMINI_API_KEY` or set it to empty.

---

## Troubleshooting

### Issue: "API key not valid"
**Solution**: 
- Check if API key is correct
- Make sure there are no extra spaces
- Verify key is enabled in Google AI Studio

### Issue: "Quota exceeded"
**Solution**:
- Wait for quota to reset (daily/monthly)
- Upgrade to paid tier
- Use fallback mode temporarily

### Issue: "Model not found"
**Solution**:
- Update google-generativeai package:
  ```bash
  pip install --upgrade google-generativeai
  ```

### Issue: "Connection timeout"
**Solution**:
- Check internet connection
- Verify firewall settings
- Try again after a few minutes

---

## Example Conversations

### User: "I'm feeling really stressed about work"

**Gemini Response:**
```
I hear that work stress can be really overwhelming. It's completely normal 
to feel this way. Here are some strategies that might help:

1. Take short breaks throughout the day
2. Practice deep breathing exercises
3. Prioritize your tasks - focus on what's most important
4. Talk to someone you trust about how you're feeling

Remember, it's okay to ask for help. Would you like to explore any of 
these strategies further, or would you prefer to talk about what's 
specifically causing the stress?
```

### User: "I can't sleep at night"

**Gemini Response:**
```
Sleep difficulties can really impact your wellbeing. Let's work on this 
together. Here are some tips for better sleep:

1. Create a bedtime routine - same time each night
2. Avoid screens 1 hour before bed
3. Try progressive muscle relaxation
4. Keep your bedroom cool and dark
5. Limit caffeine after 2 PM

Would you like me to guide you through a relaxation exercise? Or would 
you like to explore what might be keeping you awake?
```

---

## API Usage Examples

### Python
```python
import google.generativeai as genai

genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel('gemini-pro')

response = model.generate_content(
    "I'm feeling anxious. Can you help?",
    generation_config=genai.types.GenerationConfig(
        max_output_tokens=500,
        temperature=0.7,
    )
)

print(response.text)
```

### JavaScript (Frontend)
```javascript
const response = await fetch('/api/ai/chat', {
    method: 'POST',
    headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
    },
    body: JSON.stringify({
        message: "I need someone to talk to",
        history: [] // Optional conversation history
    })
});

const data = await response.json();
console.log(data.response);
```

---

## Best Practices

### 1. **Secure Your API Key**
- Never commit `.env` to git
- Use environment variables in production
- Rotate keys periodically

### 2. **Monitor Usage**
- Check quota usage in Google AI Studio
- Set up alerts for high usage
- Implement rate limiting if needed

### 3. **Handle Errors Gracefully**
- Always have fallback responses
- Log errors for debugging
- Show user-friendly messages

### 4. **Optimize Requests**
- Keep prompts concise
- Limit conversation history
- Use appropriate temperature settings

---

## Comparison: Gemini vs OpenAI

| Feature | Gemini | OpenAI |
|---------|--------|--------|
| **Free Tier** | ✅ Generous | ❌ Limited |
| **Speed** | ⚡ Fast | ⚡ Fast |
| **Quality** | 🌟 Excellent | 🌟 Excellent |
| **Setup** | 🟢 Easy | 🟢 Easy |
| **Cost** | 💰 Lower | 💰 Higher |
| **API Key** | Free | Requires payment |

---

## Additional Resources

- **Gemini Documentation**: https://ai.google.dev/docs
- **API Reference**: https://ai.google.dev/api
- **Pricing**: https://ai.google.dev/pricing
- **Community**: https://developers.googleblog.com/

---

## Support

If you encounter issues:
1. Check this guide
2. Review error messages
3. Check Google AI Studio status
4. Contact HeartHeal support

---

**Your AI chatbot is now powered by Google Gemini!** 🎉

Users can now get 24/7 compassionate support through advanced AI technology.
