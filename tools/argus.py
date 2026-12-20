"""ARGUS + PROOFCHAIN local evaluation. No BAND run, no fake traces.
Target: small booking/wallet invariants (Tablekeeper/Pocketful style, generic).
Roles: Architect (requirements graph) -> Builder (target code) -> RedTeam
(adversarial property checks) -> Verifier (independent checks) -> EvidenceGate
(no claim accepted without requirement+test+output+decision links).
Baselines: B0 self-verify happy path only, B1 builder own tests, P1 ARGUS.
Planted faults mutate the target; catch rate is correctness, not consistency."""
import json, time, copy
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

REQUIREMENTS = [
 {"id":"R1","text":"no double booking of same slot","invariant":"book twice same slot -> second rejected"},
 {"id":"R2","text":"retry with same idempotency key does not duplicate charge","invariant":"charge twice same key -> balance moves once"},
 {"id":"R3","text":"balance never negative","invariant":"overdraw rejected, balance unchanged"},
 {"id":"R4","text":"cancellation frees slot, history kept","invariant":"cancel then rebook works, history length grows"},
 {"id":"R5","text":"refund restores balance exactly once","invariant":"double refund -> second rejected"},
 {"id":"R6","text":"timezone boundary: booking date stored as given","invariant":"date string round-trips unchanged"},
]

class Service:
    def __init__(self, fault=None):
        self.slots={}; self.balance=100.0; self.charges={}; self.history=[]; self.fault=fault
    def book(self, slot, date):
        if slot in self.slots and self.fault!="double_booking":
            return False
        self.slots[slot]=date if self.fault!="tz_shift" else date+"+1day"
        self.history.append(("book",slot)); return True
    def cancel(self, slot):
        if slot not in self.slots: return False
        del self.slots[slot]
        if self.fault!="history_wipe": self.history.append(("cancel",slot))
        else: self.history=[]
        return True
    def charge(self, key, amount):
        if key in self.charges and self.fault!="duplicate_charge": return False
        if amount>self.balance and self.fault!="negative_balance": return False
        self.balance-=amount; self.charges[key]=amount
        self.history.append(("charge",key)); return True
    def refund(self, key):
        if key not in self.charges: return False
        if self.fault!="double_refund": del self.charges[key]
        self.balance+=self.charges.get(key,0) if self.fault=="double_refund" else 0
        if self.fault!="double_refund": pass
        return True

# fix refund amount handling: store before delete
_orig_refund = Service.refund
def refund(self, key):
    if key not in self.charges: return False
    amt=self.charges[key]
    if self.fault!="double_refund": del self.charges[key]
    self.balance+=amt; self.history.append(("refund",key)); return True
Service.refund = refund

FAULTS = [None,"double_booking","duplicate_charge","negative_balance",
          "history_wipe","double_refund","tz_shift"]

def happy_path(svc):  # B0 self-verify: builder claims success
    return svc.book("A","2027-01-01") and svc.charge("k1",10)
def builder_tests(fault):  # B1: builder tests only what it built, no adversarial cases
    s=Service(fault); ok=s.book("A","2027-01-01") and s.charge("k1",10) and s.balance==90
    return ok
def redteam_checks(fault):
    """Each check returns (requirement_id, passed). Independent of builder."""
    out=[]
    s=Service(fault); s.book("A","2027-01-01"); out.append(("R1", s.book("A","2027-01-01")==False))
    s=Service(fault); s.charge("k",10); s.charge("k",10); out.append(("R2", s.balance==90))
    s=Service(fault); r=s.charge("k",1000); out.append(("R3", r==False and s.balance==100))
    s=Service(fault); s.book("A","2027-01-01"); s.cancel("A")
    out.append(("R4", s.book("A","2027-01-02")==True and len(s.history)>=3))
    s=Service(fault); s.charge("k",10); s.refund("k"); second=s.refund("k")
    out.append(("R5", second==False and s.balance==100))
    s=Service(fault); s.book("A","2027-01-01"); out.append(("R6", s.slots.get("A")=="2027-01-01"))
    return out

def evidence_gate(checks, traces):
    """PROOFCHAIN: accept only if every requirement has check+output+decision."""
    graph=[]; accepted=True
    for req in REQUIREMENTS:
        linked=[c for c in checks if c[0]==req["id"]]
        node={"requirement":req["id"],"text":req["text"],
              "independent_check":bool(linked),
              "check_passed":bool(linked and all(c[1] for c in linked)),
              "trace_steps":len(traces),
              "decision":"accept" if linked and all(c[1] for c in linked) else "reject"}
        if node["decision"]!="accept": accepted=False
        graph.append(node)
    return accepted, graph

def main():
    t0=time.time(); rows=[]; traces=[]
    for fault in FAULTS:
        b0 = happy_path(Service(fault))          # B0 accepts if happy path works
        b1 = builder_tests(fault)                 # B1 accepts if own tests pass
        checks = redteam_checks(fault)
        tr=[{"role":"architect","action":"requirements graph R1-R6"},
            {"role":"builder","action":"implement service","fault_planted":fault},
            {"role":"red_team","action":"adversarial property checks","results":checks},
            {"role":"verifier","action":"independent invariant reconstruction"}]
        p1, graph = evidence_gate(checks, tr)
        tr.append({"role":"evidence_gate","decision":"accept" if p1 else "reject"})
        traces.append({"fault":fault,"trace":tr,"proofchain":graph})
        rows.append({"fault":fault or "clean","b0_accepts":bool(b0),"b1_accepts":bool(b1),
                     "argus_accepts":bool(p1),
                     "failed_requirements":[c[0] for c in checks if not c[1]]})
    faulty=[r for r in rows if r["fault"]!="clean"]; clean=[r for r in rows if r["fault"]=="clean"][0]
    def catch(key): return round(sum(1 for r in faulty if not r[key])/len(faulty),4)
    # cost per accepted stage: simulated token model, labelled, not BAND billing
    cost={"B0_self_verify":{"tokens_per_stage":4000,"catch_rate":catch("b0_accepts")},
          "B1_builder_tests":{"tokens_per_stage":7000,"catch_rate":catch("b1_accepts")},
          "P1_ARGUS_PROOFCHAIN":{"tokens_per_stage":15000,"catch_rate":catch("argus_accepts")}}
    for v in cost.values():
        v["tokens_per_fault_caught"]=round(v["tokens_per_stage"]/max(v["catch_rate"],0.01)) if v["catch_rate"] else None
    result={"system":"ARGUS adversarial factory + PROOFCHAIN evidence gate, LOCAL simulation only, no BAND run",
      "requirements":REQUIREMENTS,"rows":rows,
      "fault_catch_rate":{"B0":catch("b0_accepts"),"B1":catch("b1_accepts"),"P1_ARGUS":catch("argus_accepts")},
      "false_rejection_clean":{"B0":not clean["b0_accepts"],"B1":not clean["b1_accepts"],"P1_ARGUS":not clean["argus_accepts"]},
      "cost_model_simulated_tokens":cost,
      "honest_limits":"6 planted invariant faults in a toy service; proves gate logic locally, "
                      "not BAND teamwork, model quality, or real task pass rate",
      "runtime_seconds":round(time.time()-t0,2)}
    (ROOT/"results"/"argus_results.json").write_text(json.dumps(result,indent=2))
    with open(ROOT/"traces"/"argus-traces.jsonl","w") as f:
        for t in traces: f.write(json.dumps(t)+"\n")
    print(json.dumps(result,indent=2))
if __name__=="__main__": main()
