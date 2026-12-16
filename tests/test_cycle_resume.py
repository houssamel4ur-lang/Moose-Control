#!/usr/bin/env python3
"""Simulate Apple->Mara one cycle, interrupt mid-way, resume from last confirmed step, no duplicate publish."""
import json,os
state={"steps_done":[],"published":[]}
def run(state,crash_after=None):
    for step in ["ack","bridge_publish","verify","report"]:
        if step in state["steps_done"]: continue  # idempotent resume
        if step=="bridge_publish":
            key="002-ES-bridge"
            if key not in state["published"]: state["published"].append(key)
        state["steps_done"].append(step)
        if crash_after==step: return state  # simulated stop
    return state
s=run({"steps_done":[],"published":[]},crash_after="bridge_publish")
assert s["published"]==["002-ES-bridge"]
s=run(s)  # resume
assert s["steps_done"]==["ack","bridge_publish","verify","report"],s
assert len(s["published"])==1,"duplicate publish!"
print("PASS cycle+resume no duplicate",s)
