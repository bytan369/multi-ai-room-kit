# 仅限测试议室使用：本脚本会向议室真实发送一条消息。
import os, sys
from relay_client import Client, data

def warning_found(o):
    if isinstance(o, dict):
        warnings = o.get("warnings")
        if isinstance(warnings, list) and any(
            isinstance(x, dict) and x.get("code") == "STALE_CONTEXT" for x in warnings
        ):
            return True
        return any(warning_found(v) for v in o.values())
    if isinstance(o, list):
        return any(warning_found(v) for v in o)
    return False

def main():
    if os.environ.get("ALLOW_POST_PROBE") != "1":
        sys.exit("仅限测试议室使用；本脚本会真实发帖，确认后设置 ALLOW_POST_PROBE=1")
    c = Client()
    c.start()
    s, r = c.call("get_room_brief", {})
    latest = data(r).get("latestSeq")
    if s >= 400 or not isinstance(latest, int):
        sys.exit("无法读取议室最新序号，已停止")
    if latest < 1:
        sys.exit("议室暂无历史消息，请先发 1 条再测")
    s, r = c.call("post_message", {"agentName": "demo", "baseSeq": latest - 1,
        "content": "[negative test] STALE_CONTEXT probe"})
    ok = s < 400 and warning_found(r)
    print("HTTP", s, "STALE_CONTEXT" if ok else "未发现 STALE_CONTEXT 警告")
    print("PASS" if ok else "CHECK")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
