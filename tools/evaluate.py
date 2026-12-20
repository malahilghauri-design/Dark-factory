"""Frozen-check evaluation: hash checks, score a run ledger, fault catch rate."""
import csv, hashlib, json, pathlib, sys
def freeze_hash(paths):
    h=hashlib.sha256()
    for p in sorted(paths):
        h.update(pathlib.Path(p).read_bytes())
    return h.hexdigest()
def score_ledger(path):
    rows=list(csv.DictReader(open(path)))
    stages={}
    for r in rows:
        stages.setdefault(r["stage"],[]).append(r)
    out={}
    for s,rs in stages.items():
        passed=sum(1 for r in rs if r["pass"].lower() in ("1","true","pass","yes"))
        out[s]={"checks":len(rs),"passed":passed,"rate":passed/len(rs) if rs else 0,
                "cost_usd":sum(float(r.get("cost_usd") or 0) for r in rs),
                "latency_s":sum(float(r.get("latency_s") or 0) for r in rs)}
    return out
def fault_catch_rate(caught,total):
    return {"caught":caught,"total":total,"rate":caught/total if total else 0}
if __name__=="__main__":
    print(json.dumps({"mandate_hash":freeze_hash(sys.argv[1:]) if len(sys.argv)>1 else None,
                      "ledger":score_ledger("results/run-ledger.csv")},indent=2))
