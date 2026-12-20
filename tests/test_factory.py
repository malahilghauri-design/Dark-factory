import subprocess, sys
sys.path.insert(0,"tools")
from evaluate import freeze_hash, fault_catch_rate, score_ledger
assert len(freeze_hash(["mandates/planner.md"]))==64
assert fault_catch_rate(75,81)["rate"]>0.92
assert isinstance(score_ledger("results/run-ledger.csv"),dict)
r=subprocess.run(["python3","tools/mandate_lint.py","mandates/planner.md","mandates/builder.md","mandates/checker.md","mandates/verifier.md"],capture_output=True,text=True)
assert r.returncode==0 and "PASS" in r.stdout, r.stdout
# separation of duties present in mandates
texts={n:open(f"mandates/{n}.md").read().lower() for n in ["planner","builder","checker","verifier"]}
assert "never write production code" in texts["planner"]
assert "never mark your own work verified" in texts["builder"]
assert "before reading the implementation" in texts["checker"]
assert "only seat that can accept" in texts["verifier"]
assert "planted faults" in texts["verifier"]
print("factory tests pass")

def test_argus_catches_planted_faults():
    import sys; sys.path.insert(0,'tools')
    from argus import redteam_checks, evidence_gate
    assert evidence_gate(redteam_checks(None),[])[0] is True
    assert evidence_gate(redteam_checks("double_booking"),[])[0] is False
