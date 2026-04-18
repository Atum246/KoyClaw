#!/usr/bin/env bash
set -euo pipefail
echo -e "\033[0;36m\033[1m🚀🦞 KoyClaw Setup — Koyeb Edition\033[0m"
export NEOCLAW_PLATFORM="koyeb"
missing=0;[ -z "${LLM_API_KEY:-}" ]&&echo "Missing LLM_API_KEY"&&missing=1;[ -z "${LLM_MODEL:-}" ]&&echo "Missing LLM_MODEL"&&missing=1;[ -z "${GATEWAY_TOKEN:-}" ]&&echo "Missing GATEWAY_TOKEN"&&missing=1;[ "$missing"-eq 1 ]&&exit 1
python3 /app/workspace-sync.py --restore 2>/dev/null||true
ch="{}";[ -n "${TELEGRAM_BOT_TOKEN:-}" ]&&ch="{\"telegram\":{\"token\":\"$TELEGRAM_BOT_TOKEN\"}}";[ "${WHATSAPP_ENABLED:-false}"="true" ]&&ch=$(echo "$ch"|python3 -c "import sys,json;c=json.load(sys.stdin);c['whatsapp']={'enabled':True};print(json.dumps(c))" 2>/dev/null||echo "$ch")
cat>/root/.openclaw/openclaw.json<<EOF
{"gateway":{"port":7861,"token":"$GATEWAY_TOKEN"},"models":{"default":"$LLM_MODEL","apiKey":"$LLM_API_KEY"},"channels":$ch,"workspace":{"path":"/root/.openclaw/workspace"},"heartbeat":{"enabled":true,"intervalMinutes":30}}
EOF
echo -e "\033[0;32m✅ KoyClaw ready!\033[0m"
