#!/usr/bin/env python3
# Dashboard from registry+events only. Unknown = UNKNOWN, never invented.
import json,glob,os,datetime
reg=json.load(open("registry.json")) if os.path.exists("registry.json") else {}
ev=[json.load(open(f)) for f in glob.glob("events/**/*.json",recursive=True)]
out=["# Moose Control Dashboard",f"Generated: {datetime.datetime.utcnow():%Y-%m-%d %H:%M} GMT (from registry.json + events/ only)","","## Moose"]
agents=reg.get("agents") or reg.get("moose") or []
if isinstance(agents,dict):agents=list(agents.values())
for a in agents:out.append(f"- {a.get('id','UNKNOWN')} {a.get('name','')} niche={a.get('niche','UNKNOWN')} status={a.get('status','UNKNOWN')}")
if not agents:out.append("- UNKNOWN (registry has no agents list)")
out+=["",f"## Events recorded: {len(ev)}"]
for e in sorted(ev,key=lambda x:x.get("ts_gmt",""))[-20:]:out.append(f"- {e.get('ts_gmt')} {e.get('muse_id')} {e.get('type')} {e.get('summary')} {e.get('done','')}/{e.get('total','')}")
out+=["","## Current tasks"]
for f in sorted(glob.glob("tasks/CURRENT_TASK-*.md")):out.append(f"- {f}: "+open(f).readline().strip())
open("DASHBOARD.md","w").write("\n".join(out)+"\n");print("DASHBOARD.md written, events",len(ev))
