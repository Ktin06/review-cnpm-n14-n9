import json, subprocess, sys, time, uuid
from playwright.sync_api import sync_playwright
from pathlib import Path
BASE="http://localhost:5173"; SH=Path(__file__).parent/"shots"
import os
PW={u:os.environ["RV_PW_"+u.upper()] for u in ("admin01","coordinator01","warehouse01")}
def db(sql):
    r=subprocess.run(["docker","exec","-i","fulfillops-rv-postgres-1","psql","-U","fulfillops","-d","fulfillops","-At","-F"," | ","-c",sql],capture_output=True,text=True,encoding="utf-8")
    return (r.stdout+r.stderr).strip()
class U:
    def __init__(s,b,name,w=1440,h=900):
        s.name=name; s.c=b.new_context(viewport={"width":w,"height":h},locale="vi-VN",timezone_id="Asia/Ho_Chi_Minh",color_scheme="light"); s.p=s.c.new_page(); s.p.set_default_timeout(12000)
        s.p.goto(BASE); s.p.wait_for_selector("input"); i=s.p.locator("input"); i.nth(0).fill(name); i.nth(1).fill(PW[name]); s.p.locator("form button[type=submit], form button.primary-button").first.click(); s.p.wait_for_selector("nav, .nav-item")
    def go(s,path): s.p.goto(BASE+path); s.p.wait_for_load_state("networkidle"); return s.p
    def shot(s,n,full=True): s.p.wait_for_timeout(250); s.p.screenshot(path=str(SH/(n+".png")),full_page=full)
    def api(s,m,path,body=None,key=None):
        return s.p.evaluate("""async([m,path,body,key])=>{const t=document.cookie.split('; ').find(x=>x.startsWith('fulfillops_csrf='))?.slice(16);const h={'Content-Type':'application/json','X-CSRF-Token':decodeURIComponent(t||'')};if(key)h['Idempotency-Key']=key;const r=await fetch(path,{method:m,headers:h,body:body?JSON.stringify(body):undefined});return [r.status,await r.json().catch(()=>null)]}""",[m,path,body,key])
