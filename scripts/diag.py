#!/usr/bin/env python3
import glob
import os
import signal
import subprocess
import sys

print("DIAG python", sys.version.split()[0])
print("DIAG uid", os.getuid(), "euid", os.geteuid())
print("DIAG tmpdir", repr(os.environ.get("TMPDIR")))
print("DIAG path", repr(os.environ.get("PATH")))
print("DIAG cwd", repr(os.getcwd()))
for pattern in ("/tmp/.tmp*", "/tmp/tmp*"):
    for d in glob.glob(pattern):
        try:
            entries = os.listdir(d)
        except Exception as e:
            entries = "ERR " + repr(e)
        print("DIAG dir", d, repr(entries))
try:
    print("DIAG frontend", repr(os.listdir("/app/frontend")))
except Exception as e:
    print("DIAG frontend ERR", repr(e))
try:
    with open("/app/frontend/diag_test", "w") as f:
        f.write("x")
    print("DIAG frontend write OK")
except Exception as e:
    print("DIAG frontend write denied", repr(e))

if os.path.exists("/readflag"):
    print("DIAG readflag mode", oct(os.stat("/readflag").st_mode))


def _ignore_alarm():
    signal.signal(signal.SIGALRM, signal.SIG_IGN)


p = subprocess.Popen(
    ["/readflag"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    preexec_fn=_ignore_alarm,
)
buf = b""
while b"input your answer: " not in buf:
    c = p.stdout.read(1)
    if not c:
        break
    buf += c
print("DIAG readflag_header", repr(buf[:200]))
text = buf.decode("utf-8", "replace")
part = text.split("Solve the easy challenge first\n", 1)[-1]
part = part.split("input your answer: ", 1)[0]
lines = [x.strip() for x in part.splitlines() if x.strip()]
expr = lines[-1] if lines else ""
print("DIAG expr", repr(expr))
ans = None
try:
    ans = eval(expr, {"__builtins__": {}}, {})
except Exception as e:
    print("DIAG eval_error", repr(e))
print("DIAG answer", ans)
if ans is not None:
    p.stdin.write(str(ans).encode() + b"\n")
    p.stdin.flush()
try:
    out = p.stdout.read()
    print("DIAG readflag_rest", repr(out[:500]))
except Exception as e:
    print("DIAG readflag_read_error", repr(e))
try:
    print("DIAG readflag_rc", p.wait(timeout=5))
except Exception as e:
    print("DIAG readflag_wait_error", repr(e))
    p.kill()
