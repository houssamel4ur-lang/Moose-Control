#!/usr/bin/env python3
# Input gate: task may not start unless every check PASS. Usage: input_gate.py task.json
import json,sys,os
t=json.load(open(sys.argv[1])); checks=[]
def c(name,ok):checks.append((name,bool(ok)))
c("muse identity",t.get("muse_id"));c("task_id+revision",t.get("task_id") and t.get("revision"))
c("explicit permission/authority",t.get("authority"));c("allowed list",t.get("allowed"));c("forbidden list",t.get("forbidden"))
i=t.get("inputs",{});c("target account/blog/board",i.get("target"));c("images present+count",i.get("images") and i.get("image_count"))
c("manifest matches",i.get("manifest_ok"));c("article links+language",i.get("links") and i.get("language"))
c("schedule defined if publish", (not i.get("publish")) or i.get("schedule"));c("acceptance criteria",t.get("acceptance"));c("evidence required",t.get("evidence_required"))
for n,ok in checks:print(("PASS" if ok else "FAIL"),n)
print("GATE","PASS" if all(o for _,o in checks) else "BLOCKED - do not start");sys.exit(0 if all(o for _,o in checks) else 1)
