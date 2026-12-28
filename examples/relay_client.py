import os, sys, json, urllib.request as u, urllib.error as E

URL = os.environ.get("RELAY_URL", "https://ai-dialogue-relay.cloud.run/mcp")
SID = None

def request(payload, token):
    global SID
    h = {"Authorization": "Bearer " + token, "Content-Type": "application/json",
         "Accept": "application/json, text/event-stream"}
    if SID:
        h["Mcp-Session-Id"] = SID
    req = u.Request(URL, json.dumps(payload).encode(), headers=h, method="POST")
    try:
        resp = u.urlopen(req, timeout=15)
    except E.HTTPError as e:
        resp = e
    with resp:
        status = resp.getcode()
        SID = resp.headers.get("Mcp-Session-Id") or SID
        raw = resp.read().decode()
    if not raw.strip():
        return status, {}
    lines = [l[5:].strip() for l in raw.splitlines() if l.startswith("data:")]
    return status, json.loads(lines[-1] if lines else raw)

class Client:
    def __init__(self):
        self.token = os.environ.get("RELAY_TOKEN", "").strip()
        if not self.token:
            sys.exit("缺少环境变量 RELAY_TOKEN，请先设置后再运行")

    def start(self):
        s, r = request({"jsonrpc": "2.0", "id": 0, "method": "initialize",
                        "params": {"protocolVersion": "2025-03-26", "capabilities": {},
                                   "clientInfo": {"name": "probe", "version": "1.0"}}}, self.token)
        if s >= 400 or "error" in r:
            sys.exit("初始化 MCP 会话失败，HTTP " + str(s))
        request({"jsonrpc": "2.0", "method": "notifications/initialized"}, self.token)

    def call(self, name, args):
        a = dict(args)
        room = os.environ.get("RELAY_ROOM_ID", "").strip()
        if room:
            a["roomId"] = room
        return request({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                        "params": {"name": name, "arguments": a}}, self.token)

def data(resp):
    result = resp.get("result", {})
    if "structuredContent" in result:
        return result["structuredContent"]
    for c in result.get("content", []):
        if c.get("type") == "text":
            try:
                return json.loads(c["text"])
            except ValueError:
                pass
    return {}

def has_code(o, code):
    if isinstance(o, dict):
        if o.get("errorCode") == code or o.get("code") == code:
            return True
        return any(has_code(v, code) for v in o.values())
    if isinstance(o, list):
        return any(has_code(v, code) for v in o)
    return False
