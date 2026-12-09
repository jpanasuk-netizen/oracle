import importlib, urllib.request, socket
for m in ("edge_tts", "PIL"):
    try:
        importlib.import_module(m)
        print(m, "OK")
    except Exception as e:
        print(m, "MISSING", e)
# MPT probe
for port in (8089,):
    try:
        s = socket.create_connection(("127.0.0.1", port), timeout=3)
        s.close()
        print(f"MPT port {port}: OPEN")
    except Exception as e:
        print(f"MPT port {port}: CLOSED ({e})")
