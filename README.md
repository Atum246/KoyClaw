# 🚀🦞 KoyClaw

**Your always-on AI assistant on Koyeb — 512MB, never sleeps.**

Run [OpenClaw](https://openclaw.ai) on **Koyeb Free Tier** — always-on, no cold starts.

## 🚀 Quick Start
```bash
git clone https://github.com/Atum246/KoyClaw.git
cd KoyClaw
# Deploy via Koyeb dashboard or CLI
koyeb app init koyclaw
koyeb service create koyclaw --docker . --ports 7861:http
koyeb service set-env koyclaw LLM_API_KEY=sk-your-key LLM_MODEL=anthropic/claude-sonnet-4-6 GATEWAY_TOKEN=your-password
```

## 💬 Where Do I Chat?
`👉 https://your-app.koyeb.app`

## ✨ Features
- 🚀 Koyeb: 2 nano services × 512MB RAM, always-on
- 🤖 40+ LLM providers
- 📱 Telegram, WhatsApp, Discord
- 💾 GitHub Gist backup
- 📊 Dashboard

## 📄 License
MIT
