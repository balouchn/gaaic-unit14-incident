from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from pathlib import Path

root = Path(__file__).resolve().parents[1]
out = root / "final-submission" / "Analysis-Memo-14.pdf"
out.parent.mkdir(exist_ok=True)
styles = getSampleStyleSheet()
doc = SimpleDocTemplate(str(out), pagesize=letter, rightMargin=0.75*inch, leftMargin=0.75*inch,
                        topMargin=0.75*inch, bottomMargin=0.75*inch)
story = [
    Paragraph("<b>Analysis Memo 14 — Incident Response & Recovery</b>", styles["Title"]),
    Paragraph("CPS 5981 | IR-2026-014 | 14 December 2026", styles["Normal"]),
    Spacer(1, 12),
    Paragraph("<b>Executive Summary</b>", styles["Heading2"]),
    Paragraph("This memo analyzes a controlled simulation of a compromised third-party dependency. The exercise used the fictional Northstar Logistics Dispatch Portal and only synthetic identities, credentials, and inert metadata. It followed the correct incident sequence: declare, contain, preserve, rotate and rebuild, verify, restore, and conduct a blameless postmortem. The incident was declared as SEV-1 at minute zero, the preserve-first gate was acknowledged, and no remediation began before evidence collection and hashing.", styles["BodyText"]),
    Paragraph("<b>Containment and Preservation</b>", styles["Heading2"]),
    Paragraph("Containment disabled the fictional build identity, revoked synthetic sessions and tokens, isolated two affected workers without deleting them, and froze deployments. These actions cut reach while preserving forensic state. The next phase copied disk and log fixtures to a WORM-style sink and calculated SHA-256 hashes. The custody record identifies collection time, method, source, and artifact integrity. This sequence is important because it prevents the most common failure: destruction or alteration of evidence before facts can be established.", styles["BodyText"]),
    Paragraph("<b>Eradication and Verified Reconstruction</b>", styles["Heading2"]),
    Paragraph("Every credential class reachable by the compromised identity was rotated, and the old synthetic values were revoked. The investigation identified two affected builds and both staging and production as suspect. Rather than treating the prior release as known good, the response rebuilt from commit a7c91ef with a pinned dependency fixture and produced provenance-style metadata. This demonstrates the core assurance principle that rollback to an untrusted artifact is not recovery. A local security scan provided a clean verdict, while external ShipShield verification remains explicitly pending.", styles["BodyText"]),
    PageBreak(),
    Paragraph("<b>Recovery and Control Evidence</b>", styles["Heading2"]),
    Paragraph("The restore exercise compared AWS and GCP immutable backup primitives and point-in-time data-store restore. The AWS simulation configured S3 Object Lock and PITR and achieved a 26-minute RTO with an 8-minute RPO. The GCP simulation configured Bucket Lock and Cloud SQL PITR and achieved a 30-minute RTO with a 10-minute RPO. Both met the 60-minute RTO and 15-minute RPO targets after immutable retention and PITR were enabled. The CTOScore-style before/after fixture moved from 52 to 78 after RTO/RPO and immutable backup controls were explicitly modeled.", styles["BodyText"]),
    Paragraph("<b>Systemic Findings and Corrective Actions</b>", styles["Heading2"]),
    Paragraph("The postmortem avoided individual blame and identified systemic factors: dependency digest enforcement was absent, the build identity had excessive reach, the pre-incident artifact lacked adequate provenance, and immutable backup/PITR practices were inconsistent. Corrective actions are limited to three controlled changes: enforce pinned digests and signed provenance, scope workload credentials to least privilege, and enable immutable backups/PITR with restore testing. Each action has an owner and due date and maps to an assurance control.", styles["BodyText"]),
    Paragraph("<b>Assessment</b>", styles["Heading2"]),
    Paragraph("The exercise shows that incident response is a chain of evidence, not an isolated recovery step. Preservation supports reconstruction; credential rotation removes access; a clean source rebuild prevents reintroduction; immutable backups and PITR enable verifiable restoration; and a blameless postmortem converts operational lessons into tracked controls. The external GitHub repository, service integrations, screenshots, and service-issued PDFs still require manual completion. This package provides the complete PR-ready simulation and clearly separates local evidence from claims that require third-party verification.", styles["BodyText"]),
]
doc.build(story)
print(out)
