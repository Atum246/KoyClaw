#!/usr/bin/env python3
"""🚀🦞 KoyClaw Workspace Sync"""
import os,sys,json,time,shutil,hashlib
from pathlib import Path
from datetime import datetime,timezone
WS=Path(os.environ.get("WORKSPACE_PATH","/root/.openclaw/workspace"));SI=int(os.environ.get("SYNC_INTERVAL","300"))
GT=os.environ.get("GITHUB_GIST_TOKEN","");GI=os.environ.get("GITHUB_GIST_ID","")
HT=os.environ.get("HF_TOKEN","");HU=os.environ.get("HF_USERNAME","")
BD=Path("/tmp/koyclaw-backup");SF=Path("/tmp/koyclaw-sync-state.json")
def log(m,l="INFO"):print(f"[{datetime.now(timezone.utc).strftime('%H:%M:%S')}] {'✅'if l=='OK'else'🔄'if l=='SYNC'else'ℹ️'} {m}",flush=True)
def whash():
    h=hashlib.sha256()
    if not WS.exists():return ""
    for f in sorted(WS.rglob("*")):
        if f.is_file()and not any(p.startswith('.')for p in f.parts):
            try:h.update(str(f.relative_to(WS)).encode());h.update(f.read_bytes())
            except:continue
    return h.hexdigest()
def ls():
    if SF.exists():
        try:return json.loads(SF.read_text())
        except:pass
    return{"last_hash":"","last_sync":0,"sync_count":0}
def ss(s):SF.write_text(json.dumps(s,indent=2))
class Gist:
    def __init__(s):s.ok=bool(GT)
    def restore(s):
        if not s.ok or not GI:return False
        try:
            import urllib.request
            log(f"Gist restore: {GI}","SYNC");d=json.loads(urllib.request.urlopen(urllib.request.Request(f"https://api.github.com/gists/{GI}",headers={"Authorization":f"token {GT}"})).read())
            gd=BD/"gist";gd.mkdir(parents=True,exist_ok=True)
            for fn,fd in d.get("files",{}).items():(gd/fn).write_text(fd.get("content",""))
            for i in gd.iterdir():(WS/i.name).parent.mkdir(parents=True,exist_ok=True);shutil.copy2(i,WS/i.name)
            log("Restored!","OK");return True
        except Exception as e:log(f"Failed: {e}");return False
    def sync(s):
        if not s.ok:return False
        try:
            import urllib.request;files={}
            for f in sorted(WS.rglob("*")):
                if f.is_file()and f.stat().st_size<1000000:
                    rel=str(f.relative_to(WS))
                    if any(p.startswith('.')for p in f.parts)or any(x in rel for x in['node_modules','__pycache__']):continue
                    try:files[rel]={"content":f.read_text(errors='replace')}
                    except:continue
            payload=json.dumps({"description":f"KoyClaw {datetime.now(timezone.utc).isoformat()}","files":files}).encode()
            url=f"https://api.github.com/gists/{GI}"if GI else"https://api.github.com/gists"
            r=json.loads(urllib.request.urlopen(urllib.request.Request(url,data=payload,method="PATCH"if GI else"POST",headers={"Authorization":f"token {GT}","Content-Type":"application/json"})).read())
            log(f"Synced! {r.get('html_url','')}","OK");return True
        except Exception as e:log(f"Failed: {e}");return False
class Sync:
    def __init__(s):s.b=[]; 
    if GT:s.b.append(Gist())
    def restore(s):
        for b in s.b:
            if b.restore():return True
        return False
    def sync(s):
        for b in s.b:
            if b.sync():return True
        return False
    def daemon(s):
        log(f"Daemon (interval: {SI}s)");st=ls()
        while True:
            try:
                h=whash()
                if h!=st.get("last_hash",""):
                    if s.sync():st["last_hash"]=h;st["last_sync"]=time.time();st["sync_count"]=st.get("sync_count",0)+1;ss(st)
            except Exception as e:log(f"Error: {e}")
            time.sleep(SI)
m=Sync()
if len(sys.argv)>1:
    c=sys.argv[1]
    if c=="--restore":sys.exit(0 if m.restore()else 1)
    elif c=="--sync":sys.exit(0 if m.sync()else 1)
    elif c=="--daemon":m.daemon()
    elif c=="--status":print(json.dumps(ls(),indent=2))
else:m.sync()
