# 🦁 Simba Node 

**An Event-Driven, AI-Powered DevSecOps Orchestrator.**

## 🛑 The Problem
Modern development moves fast, but security code reviews are a massive bottleneck. 
Developers accidentally commit exposed secrets, vulnerable SQL queries, and flawed logic. Human reviewers either miss these entirely or take days to flag them, slowing down the entire CI/CD pipeline. 

## 🚀 The Solution: Simba Node
Simba Node is an automated, AI-driven security orchestrator. 
It acts as a ruthless gatekeeper for your repositories. 
The second a Pull Request or Merge Request is opened, Simba Node intercepts the payload, 
alerts the engineering team in real-time, and deploys an autonomous AI agent to analyze and patch the vulnerable code before a human even opens the file.

## ✨ Key Features
* **🤖 Agentic Security Review:** Utilizes a custom GitLab Duo AI Agent (`flow.yml`) to autonomously read MRs, identify vulnerabilities, and suggest exact code patches.
* **🎛️ Mission Control Dashboard:** A custom-built, dark-mode web UI that auto-refreshes in real-time to display an immutable ledger of intercepted security events.
* **📱 Instant Threat Alerting:** Bypasses email clutter by firing critical PR/MR security events directly to the team's Telegram via a custom bot integration.
* **⚡ Event-Driven Architecture:** Powered by a Django backend that listens for raw JSON webhook payloads and routes them seamlessly.

## 🛠️ Tech Stack
* **AI/Agentic Engine:** GitLab Duo (Agent Components, Prompts, Triggers)
* **Backend:** Python, Django
* **Frontend UI:** HTML, CSS, Vanilla JS (DOM manipulation for silent auto-refreshing)
* **Integrations:** GitHub/GitLab Webhooks, Telegram Bot API, Ngrok (Tunneling)

## 🧠 How the Nervous System Works
1.  **The Trigger:** A developer opens a Pull Request or Merge Request containing new code.
2.  **The Intercept:** A webhook fires a JSON payload to the Simba Node backend.
3.  **The Broadcast:** Django parses the event, instantly updates the Mission Control database, and fires a Telegram alert to the dev team's phones.
4.  **The AI Action:** The GitLab Duo Agent wakes up, analyzes the code diff, and comments directly on the PR with a secure fix. 

## 💻 Local Setup (For Judges)
To run the Simba Node orchestrator locally:

1. Clone the repository and navigate to the project directory.
2. Install the core dependencies:
   ```bash
   pip install -r requirements.txt