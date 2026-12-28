# 仅限测试议室使用。故意提交错误版本，验证共识不会被覆盖。
import os, sys
from relay_client import Client, data, has_code

def main():
    if os.environ.get("ALLOW_CONFLICT_PROBE") != "1":
        sys.exit("仅限测试议室使用；确认后设置 ALLOW_CONFLICT_PROBE=1")
    c = Client()
    c.start()
    def version():
        s, r = c.call("get_consensus", {})
        v = data(r).get("currentVersion")
        if s >= 400 or not isinstance(v, int):
            sys.exit("无法读取共识版本，已停止")
        return v
    before = version()
    s, r = c.call("set_consensus", {"agentName": "demo", "expectedVersion": before + 99,
        "summary": "conflict probe", "changeNote": "negative test", "sourceSeqRange": "#probe"})
    after = version()
    ok = s == 409 and has_code(r, "VERSION_CONFLICT") and before == after
    print("HTTP", s, "VERSION_CONFLICT" if has_code(r, "VERSION_CONFLICT") else "未发现 VERSION_CONFLICT",
          "version", before, "->", after)
    print("PASS" if ok else "CHECK")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
