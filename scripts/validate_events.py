#!/usr/bin/env python3
import json,glob,sys
req=["event_id","ts_gmt","muse_id","type","summary"]; types={"attendance","ack","heartbeat","step_done","blocked","error","publish","schedule","verify","decision"}
ids=set(); bad=0; n=0
for f in glob.glob("events/**/*.json",recursive=True):
 n+=1
 try:e=json.load(open(f))
 except Exception as x:print("BAD JSON",f,x);bad+=1;continue
 for k in req:
  if k not in e:print("MISSING",k,f);bad+=1
 if e.get("type") not in types:print("BAD TYPE",f);bad+=1
 if e.get("event_id") in ids:print("DUP event_id",f);bad+=1
 ids.add(e.get("event_id"))
print(f"events={n} bad={bad}");sys.exit(1 if bad else 0)
