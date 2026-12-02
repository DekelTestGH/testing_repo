import os
import subprocess

from flask import Flask, request

app = Flask(__name__)


@app.route("/run")
def run():
    cmd = request.args.get("cmd")
    return subprocess.check_output(cmd, shell=True)


@app.route("/eval")
def run_eval():
    return str(eval(request.args.get("expr")))


@app.route("/sys")
def sys_cmd():
    os.system("ls " + request.args.get("path"))
    return "ok"

# second push 1796220485
