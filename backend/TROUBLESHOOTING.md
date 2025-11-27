# 🔧 LiveKit Agent Troubleshooting Guide

## Issue: Agent says "technical issue retrieving your information" when you say "I am John"

## ✅ Confirmed Working:
- MongoDB Atlas connection ✅
- Database lookup (John found) ✅  
- Function tools registered ✅
- Agent creation ✅

## 🔍 Possible Causes & Solutions:

### 1. **LiveKit Session Connection Issue**
**Symptoms:** Agent responds but can't execute functions

**Check:**
- Is the agent actually connected to LiveKit?
- Are you using the frontend to connect to the agent?
- Is the LiveKit URL/API key correct?

**Solution:** Check your frontend connection and ensure LiveKit session is established.

### 2. **Agent Not Receiving Messages Properly**
**Symptoms:** Agent responds but ignores function triggers

**Test:** Try saying different things to trigger other responses.

**Check:** Is the agent's instructions properly loading?

### 3. **Function Execution Context Issue**
**Symptoms:** Functions exist but can't execute in LiveKit context

**Solution:** The agent might need to be restarted to reload all components.

### 4. **Frontend/Backend Communication**
**Symptoms:** Agent starts but communication breaks

**Check:** 
- Frontend console for errors
- Agent logs for connection status
- LiveKit dashboard for session info

## 🚀 Quick Test Steps:

1. **Restart the agent:**
   ```bash
   cd backend
   python src/agent.py
   ```

2. **Check agent logs** for any error messages during startup

3. **Test with a fresh browser/tab** to ensure no cache issues

4. **Verify LiveKit connection** in the frontend

## 📞 What Should Happen:
When you say "I am John", the agent should:
1. Detect the name "John" 
2. Call `lookup_customer("John")`
3. Find John's record in MongoDB
4. Return the transaction details
5. Ask for your security identifier

## 💡 Most Likely Cause:
The agent is working correctly, but there might be a **LiveKit session issue** or **frontend connection problem**.

The MongoDB integration is 100% functional - the issue is likely in the LiveKit/frontend communication layer.