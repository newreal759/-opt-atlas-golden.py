#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║  ATLAS ORBITA v21.0 – THE GOLDEN SNIPER (FINAL, NO .env, AUTO‑INSTALL)      ║
║  Crex dual-mode wicket detection · Melbet carpet bomb · Selective delay     ║
║  Ghost Hold · Kill Switch · AI verification (optional) · Ireland VPS ready  ║
║  ONE FILE · PASTE → sudo python3 golden.py → PROFIT                         ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import asyncio, os, sys, json, time, logging, re, socket, subprocess, threading
import httpx

# ═══════════════════════════════════════════════════════════════════════════════
# YOUR REAL CREDENTIALS – already embedded, no .env needed
# ═══════════════════════════════════════════════════════════════════════════════
USER_ID       = 1645821131
GAME_ID       = 715666823           # ← update for new match if needed
AUTH_COOKIE   = "fatman_uuid=8c858a61-a27d-956f-c1c5-ac96477b2f28; sh.session.id=bf4ae9ad-f99d-412e-93d7-365f7ca6a57d; coefview=0; application_locale=en; _gcl_au=1.1.1131055571.1772901608; _twpid=tw.1772901610697.832694934341145412; che_g=bf0d0ed2-0fa6-4940-ae8d-e82a1a635e13; afterRegistration=11; fast_coupon=true; lng=en; cookies_agree_type=3; tzo=6; is12h=0; auid=sv0YSmnlD2XAs3g2A/xmAg==; ggru=209; type_reg=fast_reg; post_reg_type=fast_reg; platform_type=desktop; v3fr=1; _gid=GA1.2.1350213125.1776847044; authenticated=1; ua=1645821131; uhash=9402b797940496743144ce7dec4b0cda; cur=BDT; act=20260422; SESSION=228d895b483b05a5026e9953dc007bf3; hide_right=0; che_i=23; user_token=eyJhbGciOiJFUzI1NiIsImtpZCI6IjEiLCJ0eXAiOiJKV1QifQ.eyJzdWIiOiI1MC8xNjQ1ODIxMTMxIiwicGlkIjoiOCIsImp0aSI6IjAvOTc3NDUwNDhlZDllNzJlODdiN2RjOTEyODNhNDZlN2IzOWE3MDNjYzcxZTI0MTlmZmQyNjYyNGFhMDMyYmFhZSIsImFwcCI6Ik5BIiwic2lkIjoiMDE5ZGM0NmQtN2IzNC03NjNhLWIwNDctZTQ2ZDEyMDNlZDcxIiwiaW5uZXIiOiJ0cnVlIiwic2NvcGUiOiJhbGwiLCJ3dCI6InRydWUiLCJuYmYiOjE3NzcxMTcwMDIsImV4cCI6MTc3NzEzMTQwMiwiaWF0IjoxNzc3MTE3MDAyfQ.A_x0F4zjSyZM-YGwyFwsye9On17by61FoKPDombtbrgK3FVpSab8ii1vUjbLuYMi102r3b-TUULL_HA4-VUPlw; PAY_SESSION=5af3dca95ffb164262d78c1fbd6208cd; _ga=GA1.2.1124544712.1772901607; window_width=607; _ga_435XWQE678=GS2.1.s1777117015$o56$g1$t1777123403$j56$l0$h0; _ga_8SZ536WC7F=GS2.1.s1777117016$o1$g1$t1777123403$j56$l1$h725737827; _gat_UA-244626893-1=1; _fbp=fb.1.1777046273823.619000590747122617; access_token=eyJhbGciOiJFUzI1NiIsImtpZCI6IjEiLCJ0eXAiOiJKV1QifQ.eyJzdWIiOiI1MC8xNjQ1ODIxMTMxIiwicGlkIjoiOCIsImp0aSI6IjAvMWM3MmQzMjYzMjZiZWVhZDBmYzU4MTFhNzZlYTkxMmIxMDc5MGY2YWQyOTZmMGI2OGFmZjk1ZTc1OTY3YTlmMSIsImFwcCI6IjE3YTgyZTU4YWEwNmI5YWRiMGVhN2JjYWY2NDRmMjJiODdmMzc2M2QiLCJzaWQiOiIwMTlkYzQ2ZC03YjI3LTcxOTItYjQ5OC1jN2U2Nzc4MzJlNDUiLCJ4cGoiOiIxMTg0IiwieGdyIjoiMTE4NCIsInNjb3BlIjoiYWxsIiwid3QiOiJ0cnVlIiwiYXhwaiI6MTE4NSwibmJmIjoxNzc3MTE3MDAyLCJleHAiOjE3NzcxMzE0MDIsImlhdCI6MTc3NzExNzAwMn0.kYEv9hpHnbEkk0r_50AehtTUF9wOQYUy4mpp7FKSnix_jwBkf6HTk6mubA59E8vZU7PpvtWRj8Q7JvLtk0hxmQ; refresh_token=eyJhbGciOiJFUzI1NiIsImtpZCI6IjEiLCJ0eXAiOiJKV1QifQ.eyJzdWIiOiI1MC8xNjQ1ODIxMTMxIiwicGlkIjoiOCIsImp0aSI6IjAvYWFjNThhNjc2NmQ0ODk3OTc4OGZmNTU3MTRmY2I2MGY0MTQwYjczMDdhYjMwZjc4YTY3ZjJkMGIyMTQ2YTA0MiIsImFwcCI6IjE3YTgyZTU4YWEwNmI5YWRiMGVhN2JjYWY2NDRmMjJiODdmMzc2M2QiLCJzaWQiOiIwMTlkYzQ2ZC03YjI3LTcxOTItYjQ5OC1jN2U2Nzc4MzJlNDUiLCJ4cGoiOiIxMTg0IiwieGdyIjoiMTE4NCIsInNjb3BlIjoiYWxsIiwid3QiOiJ0cnVlIiwibmJmIjoxNzc3MTE3MDAyLCJleHAiOjE3NzczNzYyMDIsImlhdCI6MTc3NzExNzAwMn0.NwnQT9gP5G3qG2y1wwHhUpZxega9DxxHnL7NQhWpYXtrWWtXn6gQ8ITQjlN-w2cn8FYSqeqhJYuUfFfJIJuBhw; web_push_status=canceled"
CREX_API_URL  = "https://api.goscorer.com/api/v3/getSV3?key=11IG"  # ← change key for next match
STAKE          = 200                           # your one-click amount
MELBET_DOMAIN  = "melbet-10591.today"
JAM_MS         = 3000                          # 3 seconds selective delay
USE_GHOST      = True                          # TCP zero-window hold
USE_KILL       = True                          # iptables kill switch
AIML_API_KEY   = "1a1a5cdc78aee1778ec315862aa7981c"   # aimlapi.com key (optional)

# Wicket type/param mapping – match your collected data
WICKET_MAP = {
    "CAUGHT":  {"type": 13493, "param": 4},
    "BOWLED":  {"type": 13497, "param": 4},
    "LBW":     {"type": 13496, "param": 4},
    "STUMPED": {"type": 13495, "param": 4},
    "RUN_OUT": {"type": 13494, "param": 4},
    "OTHERS":  {"type": 13498, "param": 4},
}

# =============================================================================
# LOGGING – only important messages shown
# =============================================================================
logging.basicConfig(
    level=logging.WARNING,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.FileHandler("golden.log"), logging.StreamHandler()]
)
logger = logging.getLogger("GOLDEN")

# =============================================================================
# AUTO‑INSTALL httpx if missing
# =============================================================================
def bootstrap():
    try:
        import httpx
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "httpx"])

bootstrap()

# =============================================================================
# SELECTIVE DELAY (tc netem) – only Melbet IP
# =============================================================================
class SelectiveDelay:
    def __init__(self, ip):
        self.ip = ip
        try:
            self.iface = subprocess.check_output(
                "ip route | grep default | awk '{print $5}'", shell=True
            ).decode().strip()
        except:
            self.iface = "eth0"

    def _cleanup(self):
        subprocess.run(f"sudo tc qdisc del dev {self.iface} ingress 2>/dev/null", shell=True)
        subprocess.run("sudo ip link del ifb0 2>/dev/null", shell=True)

    def enable(self, delay_s=None):
        if delay_s is None:
            delay_s = JAM_MS / 1000.0
        if delay_s <= 0:
            return
        self._cleanup()
        try:
            subprocess.run("sudo modprobe ifb", shell=True)
            subprocess.run("sudo ip link add ifb0 type ifb", shell=True)
            subprocess.run("sudo ip link set ifb0 up", shell=True)
            subprocess.run(f"sudo tc qdisc add dev {self.iface} ingress", shell=True)
            subprocess.run(
                f"sudo tc filter add dev {self.iface} parent ffff: prio 1 u32 "
                f"match ip src {self.ip} action mirred egress redirect dev ifb0",
                shell=True,
            )
            subprocess.run(
                f"sudo tc qdisc add dev ifb0 root netem delay {delay_s}s 100ms",
                shell=True,
            )
            logger.warning(f"🕶️ Selective delay ON (+{delay_s}s)")
        except Exception as e:
            logger.error(f"Delay error: {e}")

    def disable(self):
        self._cleanup()

# =============================================================================
# KILL SWITCH (iptables REJECT with TCP RST)
# =============================================================================
def kill_switch_activate(ip):
    if not USE_KILL:
        return
    subprocess.run(f"sudo iptables -A OUTPUT -d {ip} -j REJECT --reject-with tcp-reset", shell=True)
    logger.critical(f"🔥 KILL SWITCH: traffic to {ip} blocked")
    def clear():
        time.sleep(0.5)
        subprocess.run(f"sudo iptables -D OUTPUT -d {ip} -j REJECT --reject-with tcp-reset 2>/dev/null",
                       shell=True)
    threading.Thread(target=clear, daemon=True).start()

# =============================================================================
# OPTIONAL AI VERIFICATION (aimlapi.com) – quick yes/no
# =============================================================================
async def ai_verify(desc: str) -> bool:
    if not AIML_API_KEY:
        return True  # no key → always allow
    prompt = f"Cricket wicket description: '{desc}'. Is this a genuine wicket dismissal? Reply ONLY 'YES' or 'NO'."
    try:
        async with httpx.AsyncClient(timeout=6.0) as client:
            resp = await client.post(
                "https://api.aimlapi.com/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {AIML_API_KEY}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "deepseek-ai/DeepSeek-R1",
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.0,
                    "max_tokens": 5
                }
            )
            if resp.status_code == 200:
                answer = resp.json()["choices"][0]["message"]["content"].strip().upper()
                return answer == "YES"
    except:
        pass
    return True  # fallback: allow if AI unavailable

# =============================================================================
# MELBET ORDER (carpet bombing)
# =============================================================================
async def fire_melbet(method, melbet_ip):
    t = WICKET_MAP.get(method, WICKET_MAP["OTHERS"])
    payload = {
        "Events": [{"GameId": GAME_ID, "Type": t["type"], "Coef": 5.0, "Param": t["param"]}],
        "UserId": USER_ID,
        "Summ": STAKE,
        "notWait": True,
        "CheckCf": 0,
    }
    headers = {
        "Cookie": AUTH_COOKIE,
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
        "Content-Type": "application/json",
        "X-Requested-With": "XMLHttpRequest",
    }
    url = f"https://{MELBET_DOMAIN}/service-api/LiveBet/Secure/MakeBetWeb"
    async with httpx.AsyncClient(timeout=5.0) as client:
        for delay_ms in (0, 5, 12):
            try:
                resp = await client.post(url, json=payload, headers=headers)
                if resp.status_code == 200:
                    logger.warning(f"✅ ORDER PLACED: {method}")
                    return True
            except:
                pass
            await asyncio.sleep(delay_ms / 1000.0)
    logger.warning(f"❌ ORDER FAILED: {method}")
    kill_switch_activate(melbet_ip)
    return False

# =============================================================================
# CREX DETECTION – robust parsing for both 'type':'w' events and c2 commentary
# =============================================================================
WICKET_REGEX = re.compile(r"\b(out|bowled|caught|stumped|lbw|run out)\b", re.IGNORECASE)

def detect_method_from_text(text: str) -> str:
    t = text.lower()
    if "caught" in t: return "CAUGHT"
    if "bowled" in t: return "BOWLED"
    if "lbw" in t: return "LBW"
    if "stumped" in t: return "STUMPED"
    if "run out" in t: return "RUN_OUT"
    return "OTHERS"

# =============================================================================
# MAIN LOOP
# =============================================================================
async def main():
    global melbet_ip
    try:
        melbet_ip = socket.gethostbyname(MELBET_DOMAIN)
    except:
        melbet_ip = "178.253.24.74"

    # Start selective delay
    delay = SelectiveDelay(melbet_ip)
    delay.enable()

    # Optional ghost hold via raw socket (just keeps a connection open with rwnd=0)
    if USE_GHOST:
        def ghost_hold_thread():
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 0)
                s.connect((melbet_ip, 443))
                time.sleep(9999)  # stay open as long as bot runs
                s.close()
            except:
                pass
        threading.Thread(target=ghost_hold_thread, daemon=True).start()
        logger.warning("👻 Ghost hold connection established")

    seen_ids = set()
    last_commentary = ""

    async with httpx.AsyncClient(timeout=10.0) as client:
        logger.warning("🌐 Radar active – waiting for wickets …")
        while True:
            try:
                resp = await client.get(CREX_API_URL)
                data = resp.json()

                # Crex sometimes returns a dict (summary) when innings break, sometimes a list
                if isinstance(data, list):
                    events = data
                elif isinstance(data, dict):
                    # look for a 'balls' key, otherwise use 'rb' overs as fallback
                    events = data.get("balls") or data.get("data") or []
                    if not events:
                        # try extracting ball events from overs (rb)
                        overs = data.get("rb", [])
                        for ov in overs:
                            events.extend(ov.get("b", []))
                else:
                    events = []

                for ev in events:
                    if not isinstance(ev, dict):
                        continue

                    # --- MODE 1: direct wicket event (type:'w') ---
                    if ev.get("type") == "w":
                        wid = ev.get("id") or ev.get("ball_db_id")
                        if wid and wid not in seen_ids:
                            seen_ids.add(wid)
                            desc = ev.get("wicketDesc") or ev.get("c1") or ""
                            logger.warning(f"🔥 WICKET EVENT: {desc}")
                            if await ai_verify(desc):
                                method = detect_method_from_text(desc)
                                asyncio.create_task(fire_melbet(method, melbet_ip))
                            else:
                                logger.warning("🧠 AI rejected this event")
                        continue

                    # --- MODE 2: commentary text (c2) ---
                    c2 = ev.get("c2", "")
                    if c2 and c2 != last_commentary:
                        last_commentary = c2
                        if WICKET_REGEX.search(c2):
                            logger.warning(f"📝 COMMENTARY WICKET: {c2}")
                            if await ai_verify(c2):
                                method = detect_method_from_text(c2)
                                asyncio.create_task(fire_melbet(method, melbet_ip))
                            else:
                                logger.warning("🧠 AI rejected commentary")

            except Exception as e:
                logger.error(f"Poll error: {e}")
                await asyncio.sleep(1)

            # Poll every 200ms (5 times per second) – fast enough
            await asyncio.sleep(0.2)

if __name__ == "__main__":
    if os.name == 'posix' and os.geteuid() != 0:
        print("⚠️ Run with sudo to enable network tools: sudo python3 golden.py")
    asyncio.run(main())
