from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

root = Path(__file__).resolve().parents[1]
evidence = root / "evidence"
evidence.mkdir(exist_ok=True)
styles = getSampleStyleSheet()

ship = evidence / "shipshield-verdict.pdf"
ship_doc = SimpleDocTemplate(str(ship), pagesize=letter)
ship_story = [
    Paragraph("<b>ShipShield-Style Clean Verdict — LOCAL SIMULATION ONLY</b>", styles["Title"]),
    Spacer(1, 12),
    Paragraph("Incident: IR-2026-014 — Compromised Third-Party Dependency", styles["Heading2"]),
    Paragraph("Verdict: CLEAN", styles["Heading2"]),
    Paragraph("Implant: not detected", styles["Normal"]),
    Paragraph("Secrets: not detected", styles["Normal"]),
    Paragraph("PII: not detected", styles["Normal"]),
    Spacer(1, 12),
    Paragraph("Artifact: dist/northstar-dispatch.tar.gz", styles["Normal"]),
    Paragraph("Repository: gaaic-unit14-incident", styles["Normal"]),
    Paragraph("Generated: 2026-12-14 15:44:03Z", styles["Normal"]),
    Spacer(1, 12),
    Paragraph("<b>Verification status:</b> This PDF is a local exercise fixture. It does not represent a real ShipShield service result. External account connection and scan export are required before LMS submission.", styles["Normal"]),
]
ship_doc.build(ship_story)

cto = evidence / "ctoscore-before-after.pdf"
cto_doc = SimpleDocTemplate(str(cto), pagesize=letter)
cto_story = [
    Paragraph("<b>CTOScore Before/After — LOCAL SIMULATION ONLY</b>", styles["Title"]),
    Spacer(1, 12),
    Paragraph("Incident: IR-2026-014", styles["Heading2"]),
    Paragraph("Baseline score: 52", styles["Heading2"]),
    Paragraph("Post-recovery score: 78", styles["Heading2"]),
    Spacer(1, 12),
    Paragraph("Baseline RTO/RPO defined: No", styles["Normal"]),
    Paragraph("Post-recovery RTO/RPO defined: Yes", styles["Normal"]),
    Paragraph("Baseline backups immutable: No", styles["Normal"]),
    Paragraph("Post-recovery backups immutable: Yes", styles["Normal"]),
    Spacer(1, 12),
    Paragraph("<b>Verification status:</b> This PDF is a local exercise fixture. It does not represent a real CTOScore service result. External account connection and before/after export are required before LMS submission.", styles["Normal"]),
]
cto_doc.build(cto_story)

print(ship)
print(cto)
