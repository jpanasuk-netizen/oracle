# no_agent script-only routine: Hermes house health check ($0, no LLM)
# Checks: disk space, Vault exists, finance files exist, site network reachable
import os, shutil, datetime
now = datetime.datetime.now()
lines = [f"HOUSE HEALTH {now:%Y-%m-%d %H:%M}"]
ok = True
# disk
du = shutil.disk_usage("C:/")
free_gb = du.free / 1073741824
lines.append(f"Disk C: {free_gb:.1f} GB free")
if free_gb < 10: lines.append("⚠ LOW DISK"); ok = False
# vault core files
vault = "C:/Users/jpana/Documents/HermesVault"
for f in ["INDEX.md", "30-CashWar/PIPES.md", "70-Finance/KPI_SCORECARD.md"]:
    p = os.path.join(vault, f)
    good = os.path.exists(p) and os.path.getsize(p) > 50
    lines.append(f"{'OK' if good else '⚠ MISSING'}: {f}")
    ok = ok and good
# site network reachability (follow redirects to custom domains; UA required — bare python-UA gets 403)
import urllib.request
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
class RedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        new = urllib.request.Request(newurl, method="GET")
        new.add_header("User-Agent", UA)
        return new
opener = urllib.request.build_opener(RedirectHandler)
for site in ["generatorsizer", "solarsizer", "weldingcalc"]:
    url = f"https://jpanasuk-netizen.github.io/{site}/"
    try:
        req = urllib.request.Request(url, method="GET")
        req.add_header("User-Agent", UA)
        code = opener.open(req, timeout=20).status
        lines.append(f"OK: {site} -> {code}")
    except Exception as e:
        lines.append(f"⚠ {site} UNREACHABLE: {str(e)[:50]}")
        ok = False
# video uploads status
us = os.path.join(vault, "50-YouTube/machine-room/UPLOAD_STATUS.md")
lines.append(f"{'OK' if os.path.exists(us) else '⚠ MISSING'}: UPLOAD_STATUS.md")
result = "\n".join(lines)
if not ok:
    result = "ISSUES FOUND:\n" + result
else:
    result = "[SILENT] " + result  # quiet delivery when all green — only bother when something matters
print(result)
