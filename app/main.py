import logging
import secrets
from contextlib import asynccontextmanager
from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import HTMLResponse
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from . import storage
from .config import (SCAN_INTERVAL_SECONDS, API_ACCESS_TOKEN, watchlist,\n                     MARKET_SCOPE, STRATEGY_MODES, RESEARCH_EVIDENCE)
from .monitor import run_scan
from .decision import latest_decisions

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
scheduler = AsyncIOScheduler(timezone="UTC")

@asynccontextmanager
async def lifespan(app: FastAPI):
    storage.initialise()
    scheduler.add_job(run_scan, "interval", seconds=SCAN_INTERVAL_SECONDS,
                      id="market_scan", replace_existing=True, max_instances=1,
                      coalesce=True)
    scheduler.start()
    logging.info("Scheduler started; interval=%s seconds", SCAN_INTERVAL_SECONDS)
    yield
    scheduler.shutdown(wait=False)

app = FastAPI(title="Market Intelligence AI", version="0.2.0", lifespan=lifespan)

def _authorise(authorization: str | None):
    if not API_ACCESS_TOKEN:
        raise HTTPException(status_code=503, detail="Manual scan is disabled until API_ACCESS_TOKEN is configured")
    supplied = (authorization or "").removeprefix("Bearer ").strip()
    if not secrets.compare_digest(supplied, API_ACCESS_TOKEN):
        raise HTTPException(status_code=401, detail="Invalid API token")

@app.get("/health")
async def health():
    return {"status": "ok", "service": "market-intelligence-ai",
            "trading_enabled": False, "decision_engine": "fail-closed-v1",
            "scheduler_interval_seconds": SCAN_INTERVAL_SECONDS,\n            "market_scope": MARKET_SCOPE, "strategy_modes": STRATEGY_MODES,\n            "research_evidence": RESEARCH_EVIDENCE}

@app.get("/watchlist")
async def get_watchlist():
    return {"market_scope": MARKET_SCOPE, "symbols": watchlist(),\n            "strategy_modes": STRATEGY_MODES, "research_evidence": RESEARCH_EVIDENCE}

@app.get("/quotes/latest")
async def get_latest_quotes():
    return {"quotes": storage.latest_quotes()}

@app.get("/decisions")
async def get_decisions():
    decisions = latest_decisions()
    return {"decisions": decisions, "trade_count": 0,
            "no_trade_count": len(decisions), "trading_enabled": False}

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard():
    return HTMLResponse("""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Market Intelligence AI — Decision Board</title>
<style>
:root{color-scheme:dark;font-family:Arial,sans-serif;background:#101820;color:#eef2f5}
body{margin:0;padding:22px;max-width:1100px;margin:auto}h1{font-size:25px;margin-bottom:6px}
.sub{color:#aab7c4;margin-bottom:20px}.notice{background:#29251a;border:1px solid #75602a;padding:13px;border-radius:9px;margin:14px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
.card{background:#1b2833;border:1px solid #344553;border-radius:10px;padding:15px}
.status{font-size:20px;font-weight:700;color:#ffcc66}.muted{color:#aab7c4;font-size:13px}
.price{font-size:22px;margin:10px 0}.reason{font-size:13px;line-height:1.5}
ul{padding-left:19px;font-size:13px;line-height:1.55}footer{margin-top:20px;color:#9aabb8;font-size:12px}
</style></head><body>
<h1>Market Intelligence AI</h1><div class="sub">Trade decision board · live service assessment</div>
<div class="notice"><strong>Decision rule:</strong> NO TRADE until technical, catalyst, liquidity and risk checks are all supported by verified data. No orders are placed by this system.</div>
<div id="summary" class="sub">Loading latest assessment…</div><div id="cards" class="grid"></div>
<footer id="updated">Waiting for first quote scan. This page refreshes every 60 seconds.</footer>
<script>
async function refresh(){
 const summary=document.getElementById('summary'), cards=document.getElementById('cards');
 try{
  const r=await fetch('/decisions',{cache:'no-store'}); if(!r.ok) throw new Error('HTTP '+r.status);
  const data=await r.json(); summary.textContent=data.trade_count+' TRADE · '+data.no_trade_count+' NO TRADE · order execution disabled';
  cards.innerHTML='';
  if(!data.decisions.length) cards.innerHTML='<div class="card">No quotes stored yet. Wait for a scheduled scan or trigger a manual scan.</div>';
  for(const d of data.decisions){
   const card=document.createElement('section'); card.className='card';
   const title=document.createElement('h2'); title.textContent=d.symbol; card.appendChild(title);
   const status=document.createElement('div'); status.className='status'; status.textContent=d.decision+' — '+d.assessment; card.appendChild(status);
   const price=document.createElement('div'); price.className='price'; price.textContent=d.price==null?'Price unavailable':d.price+' '+(d.currency||''); card.appendChild(price);
   const meta=document.createElement('div'); meta.className='muted'; meta.textContent=(d.exchange||'Exchange unknown')+' · '+(d.change_percent==null?'Change n/a':d.change_percent.toFixed(2)+'%')+' · quote age '+(d.quote_age_seconds==null?'unknown':d.quote_age_seconds+'s'); card.appendChild(meta);
   const reason=document.createElement('p'); reason.className='reason'; reason.textContent=d.reason; card.appendChild(reason);
   const heading=document.createElement('strong'); heading.textContent='Outstanding checks'; card.appendChild(heading);
   const list=document.createElement('ul'); for(const item of d.missing_requirements){const li=document.createElement('li');li.textContent=item;list.appendChild(li)} card.appendChild(list);
   cards.appendChild(card);
  }
  document.getElementById('updated').textContent='Last refreshed: '+new Date().toLocaleString();
 }catch(e){summary.textContent='Unable to load decisions: '+e.message}
}
refresh();setInterval(refresh,60000);
</script></body></html>""")

@app.post("/scan/now")
async def scan_now(authorization: str | None = Header(default=None)):
    _authorise(authorization)
    return await run_scan()
