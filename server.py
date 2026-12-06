import os, secrets, subprocess, threading, time
from collections import deque
from flask import Flask, request, session, redirect, render_template, jsonify
app=Flask(__name__)
app.secret_key=os.environ.get("SESSION_SECRET") or secrets.token_hex(32)
PASSWORD=os.environ.get("ADMIN_PASSWORD")
logs=deque(maxlen=300)
worker=None
lock=threading.Lock()
def log(s): logs.append(time.strftime("%H:%M:%S")+"  "+s)
def auth():
    return bool(PASSWORD and session.get("ok"))
@app.get("/")
def home():
    if not auth(): return redirect("/login")
    return render_template("dashboard.html")
@app.route("/login",methods=["GET","POST"])
def login():
    if request.method=="POST":
        if PASSWORD and secrets.compare_digest(request.form.get("password",""),PASSWORD):
            session["ok"]=True; return redirect("/")
        return render_template("login.html",error="Login failed")
    return render_template("login.html")
@app.post("/logout")
def logout(): session.clear(); return redirect("/login")
@app.get("/api/status")
def status():
    if not auth(): return jsonify(error="unauthorized"),401
    return jsonify(running=bool(worker and worker.poll() is None))
@app.post("/api/start")
def start():
    global worker
    if not auth(): return jsonify(error="unauthorized"),401
    with lock:
        if worker and worker.poll() is None: return jsonify(ok=True,message="Already running")
        # Safe placeholder worker; replace only with a program you own and are authorized to operate.
        worker=subprocess.Popen(["python","worker.py"],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
        threading.Thread(target=collect,args=(worker,),daemon=True).start()
        log("Worker started")
    return jsonify(ok=True)
def collect(p):
    for line in p.stdout: log(line.rstrip()[:500])
    log("Worker exited")
@app.post("/api/stop")
def stop():
    if not auth(): return jsonify(error="unauthorized"),401
    with lock:
        if worker and worker.poll() is None: worker.terminate(); log("Worker stop requested")
    return jsonify(ok=True)
@app.get("/api/logs")
def getlogs():
    if not auth(): return jsonify(error="unauthorized"),401
    return jsonify(lines=list(logs))
if __name__=="__main__": app.run(host="0.0.0.0",port=int(os.getenv("PORT","10000")))
