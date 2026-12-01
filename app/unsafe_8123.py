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
    return str(eval(request.args.get("expr")))  # noqa: S307


@app.route("/sys")
def sys_cmd():
    os.system("ls " + request.args.get("path"))
    return "ok"


@app.route("/sys2")
def sys_cmd2():
    os.system("cat " + request.args.get("f"))
    return "ok"
# second push
