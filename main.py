"""Deployment Readiness and Quality Gates. Synthetic data only."""
GATES={"scenario_pass_rate":0.95,"escalation_recall":0.98,"identity_verification_rate":1.0}
LIMITS={"p95_latency_ms":1200,"unsupported_claim_rate":0.0}

def check_release(metrics):
    checks=[]
    for name,threshold in GATES.items():
        checks.append({"gate":name,"value":metrics.get(name),"threshold":threshold,"passed":metrics.get(name,0)>=threshold})
    for name,limit in LIMITS.items():
        checks.append({"gate":name,"value":metrics.get(name),"threshold":limit,"passed":metrics.get(name,10**9)<=limit})
    checks.append({"gate":"human_fallback_available","value":metrics.get("human_fallback_available"),"threshold":True,
                   "passed":metrics.get("human_fallback_available") is True})
    failed=[c["gate"] for c in checks if not c["passed"]]
    return {"decision":"go" if not failed else "no go","failed_gates":failed,"checks":checks,
            "rollback":"restore previous prompt and flow version, keep human fallback on" if failed else "not needed"}

def demo():
    return check_release({"scenario_pass_rate":0.97,"escalation_recall":0.99,"identity_verification_rate":1.0,
                          "p95_latency_ms":850,"unsupported_claim_rate":0.0,"human_fallback_available":True})

if __name__=='__main__':
    print(demo())
