from agents.logs_agent import analyze_logs
from agents.metrics_agent import detect_high_cpu
from agents.remediation_agent import remediate

def run_incident_workflow(payload):
    issue = analyze_logs("default", "sample-pod")
    metrics = detect_high_cpu()
    remediation = remediate(issue)

    return {
        "issue": issue,
        "metrics": metrics,
        "remediation": remediation
    }
