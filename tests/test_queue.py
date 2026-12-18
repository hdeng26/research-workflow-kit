import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import importlib.util

spec = importlib.util.spec_from_file_location("runner", Path(__file__).resolve().parents[1] / "automation" / "research_queue.py")
q = importlib.util.module_from_spec(spec)
spec.loader.exec_module(q)


class TestQueue(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.root = self.base / "study"
        self.root.mkdir()
        self.sh = lambda *a: subprocess.check_output(a, cwd=self.root, text=True).strip()
        self.sh("git", "init", "-q", "-b", "research/test")
        self.sh("git", "config", "user.name", "Test")
        self.sh("git", "config", "user.email", "test@example.invalid")
        self.sh("git", "remote", "add", "origin", "https://github.com/example/study.git")
        self.file = self.root / "report.md"
        self.file.write_text("old")
        self.sh("git", "add", "report.md")
        self.sh("git", "commit", "-qm", "Start")
        self.closed = []
        self.count = 0
        self.issue = lambda n: dict(number=n, title="Audit", body="Inspect results",
                                    labels=["research-ready"], assignees=[])
        self.plan = self.base / "study.json"
        self.cfg = dict(repo="example/study", branch="research/test", limits="local only",
                        base=qsha(self), issues=[dict(number=n, paths=["report.md"],
                        approval=q.digest(self.issue(n))) for n in (1, 2)])
        self.plan.write_text(json.dumps(self.cfg))
        import os
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(self.root)

    def api(self, url, method="GET", **data):
        if "dependencies" in url:
            return []
        if "/comments/" in url:
            return self.comment
        if method == "POST":
            self.comment = data
            return {"id": 9}
        n = int(url.split("/")[-1])
        if method == "PATCH":
            self.closed.append(n)
        obj = self.issue(n)
        obj.update(labels=[{"name": "research-ready"}],
                   html_url=f"https://github.com/example/study/issues/{n}",
                   state="closed" if n in self.closed else "open", state_reason="completed")
        return obj

    def gemini(self, prompt, mode):
        if mode == "auto_edit":
            self.count += 1
            self.file.write_text(str(self.count))
            return "Updated report"
        return json.dumps(dict(revision=qsha(self), verdict="CLEAR",
                               evidence=["report.md"], findings=[]))

    def invoke(self, verdicts, close=True):
        with patch.object(q, "api", self.api), patch.object(q, "gemini", self.gemini), \
             patch.object(q, "review", side_effect=[dict(verdict=v, findings=[] if v == "PASS" else ["fix"]) for v in verdicts]), \
             patch.object(sys, "argv", ["runner", str(self.plan), "--run"] + (["--close"] if close else [])):
            q.main()

    def test_rework_advance_and_resume(self):
        def fake_review(packet, output, sha):
            report = dict(verdict="PASS", findings=[], revision=sha)
            if self.count == 1:
                report.update(verdict="REVISION_REQUIRED", findings=["fix"])
            q.save(output, report)
            return report
        with patch.object(q, "api", self.api), patch.object(q, "gemini", self.gemini), \
             patch.object(q, "review", fake_review), \
             patch.object(sys, "argv", ["runner", str(self.plan), "--run", "--close"]):
            q.main()
        self.invoke([])
        self.assertEqual(self.count, 3)
        self.assertEqual(self.closed, [1, 2])

    def test_local_only(self):
        self.invoke(["PASS", "PASS"], False)
        self.assertEqual(self.closed, [])

    def test_blocked_and_interrupted(self):
        with self.assertRaises(SystemExit):
            self.invoke(["BLOCKED"])
        with self.assertRaises(SystemExit):
            self.invoke([])
        self.assertEqual(self.closed, [])
        self.assertEqual(self.count, 1)

    def test_limit(self):
        with self.assertRaises(SystemExit):
            self.invoke(["REVISION_REQUIRED"] * 3)
        self.assertEqual(self.count, 3)
        self.assertEqual(self.closed, [])

    def test_drift(self):
        self.issue = lambda n: dict(number=n, title="Edited", body="New",
                                    labels=["research-ready"], assignees=[])
        with self.assertRaises(SystemExit):
            self.invoke([])
        self.assertEqual(self.count, 0)

    def test_cli_chain(self):
        import os
        stub = self.base / "bin"
        stub.mkdir()
        program = """#!/usr/bin/env python3
import sys, json, subprocess
from pathlib import Path
tool = Path(sys.argv[0]).name
prompt = sys.stdin.read() if tool != "gh" else ""
sha = subprocess.check_output(["git","rev-parse","HEAD"], text=True).strip()
log = Path(__file__).parent / "calls"
with log.open("a") as file:
    file.write(tool+" ")
if tool == "gh":
    url = sys.argv[-1]
    if "dependencies" in url:
        print("[]")
    else:
        n = int(url.split("/")[-1])
        print(json.dumps(dict(number=n,title="Audit",body="Inspect results",
            labels=[dict(name="research-ready")],assignees=[],state="open",
            html_url=f"https://github.com/example/study/issues/{n}")))
elif tool == "gemini" and "auto_edit" in sys.argv:
    Path("report.md").write_text(sha)
    print("Evidence in report.md")
elif tool == "gemini":
    assert "plan" in sys.argv and sha in prompt
    print(json.dumps(dict(revision=sha,verdict="CLEAR",findings=[],evidence=["report.md"])))
else:
    assert tool == "codex" and "read-only" in sys.argv and "INTERNAL: CLEAR" in prompt
    assert sha in prompt
    out = Path(sys.argv[sys.argv.index("--output-last-message")+1])
    out.write_text(json.dumps(dict(revision=sha,verdict="PASS",findings=[],
        evidence=["report.md"],limitations="Mock only")))
"""
        for name in ["gh", "codex", "gemini"]:
            exe = stub / name
            exe.write_text(program)
            exe.chmod(0o700)
        subprocess.run([sys.executable, q.__file__, str(self.plan), "--run"],
                       check=True, env=dict(os.environ, PATH=str(stub)+":"+os.environ["PATH"]))
        self.assertEqual([t for t in (stub / "calls").read_text().split() if t != "gh"],
                         ["gemini", "gemini", "codex"] * 2)

    def test_invalid_clear(self):
        with self.assertRaises(SystemExit):
            q.internal('{"revision":"x","verdict":"CLEAR","evidence":[],"findings":[]}', "x")


def qsha(test):
    return test.sh("git", "rev-parse", "HEAD")


if __name__ == "__main__":
    unittest.main()
