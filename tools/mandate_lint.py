import re,sys,pathlib
BAD=[r'/[a-z]+/',r'\bGET\b',r'\bPOST\b',r'endpoint',r'field name',r'error code']
def lint(p):
 t=pathlib.Path(p).read_text(); return [b for b in BAD if re.search(b,t,re.I)]
if __name__=='__main__':
 bad={p:lint(p) for p in sys.argv[1:] if lint(p)}
 print('FAIL',bad) if bad else print('PASS generic mandates')
 sys.exit(1 if bad else 0)
