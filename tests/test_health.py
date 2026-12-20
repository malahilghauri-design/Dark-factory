import subprocess,time,urllib.request,json,signal
p=subprocess.Popen(["python3","app/main.py"])
try:
    time.sleep(1)
    data=json.loads(urllib.request.urlopen("http://localhost:8000/health").read())
    assert data["status"]=="ok"
    print("pass")
finally:
    p.terminate()
