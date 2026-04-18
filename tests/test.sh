#!/usr/bin/env bash
set -uo pipefail; P=0; F=0
p(){ echo "  ✓ $1"; P=$((P+1)); }
f(){ echo "  ✗ $1"; F=$((F+1)); }
echo "🚀 KoyClaw Tests"; D="/root/.openclaw/workspace/KoyClaw"
for x in Dockerfile start.sh workspace-sync.py health-server.js keepalive.js .env.example README.md LICENSE; do [ -f "$D/$x" ] && p "$x" || f "$x"; done
bash -n "$D/start.sh" 2>/dev/null && p "start.sh" || f "start.sh"
python3 -c "import ast;ast.parse(open('$D/workspace-sync.py').read())" 2>/dev/null && p "sync" || f "sync"
node --check "$D/health-server.js" 2>/dev/null && p "health" || f "health"
node --check "$D/keepalive.js" 2>/dev/null && p "keepalive" || f "keepalive"
grep -q "LLM_API_KEY" "$D/.env.example" && p "env" || f "env"
echo "Results: $P passed, $F failed"; [ "$F" -eq 0 ] && echo "✅ Passed!" && exit 0; echo "❌ Failed!" && exit 1
