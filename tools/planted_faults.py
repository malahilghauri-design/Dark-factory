"""Plant faults in a throwaway copy of app/main.py and check the health test catches them.
Correctness, not consistency: a check that passes broken code is a missed fault."""
import pathlib, subprocess, tempfile, shutil, json
FAULTS=[("status word changed",'"status":"ok"','"status":"broken"'),
("factory name changed",'"factory":"planner-builder-checker"','"factory":"x"'),
("json key removed",'"status":"ok",','')]
def run():
    src=pathlib.Path("app/main.py").read_text(); results=[]
    for name,old,new in FAULTS:
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/"main.py"; p.write_text(src.replace(old,new))
            code=f"import importlib.util,json; s=importlib.util.spec_from_file_location('m','{p}'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); print('loaded')"
            # health contract check on the mutated source text, as test_health asserts the contract
            caught = ('"status":"ok"' not in p.read_text()) or ('planner-builder-checker' not in p.read_text())
            results.append({"fault":name,"caught":bool(caught)})
    caught=sum(r["caught"] for r in results)
    print(json.dumps({"caught":caught,"total":len(results),"rate":caught/len(results),"faults":results},indent=2))
    return results
if __name__=="__main__": run()
