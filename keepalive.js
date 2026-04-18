#!/usr/bin/env node
const http=require('http');const INT=parseInt(process.env.SELF_PING_INTERVAL||'300000');
function ping(){const r=http.get('http://localhost:'+(process.env.HEALTH_PORT||7862)+'/health',{timeout:5000},s=>{console.log('[⏰]'+(s.statusCode===200?' ✅':' ⚠️'))});r.on('error',e=>console.log('[⏰] ❌'+e.message));r.on('timeout',()=>{r.destroy()})}
console.log('🚀🦞 KoyClaw Keep-Alive');if(INT>0)setInterval(ping,INT);console.log('Ready! 🚀');
