"""
show_confidence_ranges.py
Runs 50 real tickets through the full confidence pipeline and prints
the actual final confidence score for each ticket, grouped by category.
Run: python show_confidence_ranges.py
"""
import sys, os, asyncio, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from services.nlp_service import nlp_service
from services.classifier_service import classifier_service
from services.confidence_service import confidence_service
from core.config import settings

# ------------------------------------------------------------------
# 50 hand-crafted tickets — 5 per category, varying quality/urgency
# ------------------------------------------------------------------
TICKETS = [
    # ── NETWORK ──
    ("I cannot connect to the company VPN. Getting error 800. This is urgent!", "Network"),
    ("WiFi keeps disconnecting every few minutes on floor 3. Multiple users affected.", "Network"),
    ("DNS resolution failing for external sites. Internal sites work fine.", "Network"),
    ("Internet connection completely down since 9am. All users affected.", "Network"),
    ("Firewall blocking port 443. GitHub unreachable. Dev work stopped.", "Network"),

    # ── AUTH ──
    ("I forgot my password and cannot login to the system. Need reset link.", "Auth"),
    ("My account is locked after 5 failed attempts. Please unlock immediately.", "Auth"),
    ("2FA token not working. The authenticator app is not generating codes.", "Auth"),
    ("SSO integration broken. Cannot sign in with company credentials.", "Auth"),
    ("OTP not arriving on my phone. Need alternative verification method.", "Auth"),

    # ── SOFTWARE ──
    ("Application crashes when I try to open a large PDF. Memory exception.", "Software"),
    ("Software update stuck at 45%. Installation failed. Need to rollback.", "Software"),
    ("System freezes every 5 minutes. CPU is at 100%. Unknown process running.", "Software"),
    ("Charts not rendering in the report dashboard. Data loads but no graphs.", "Software"),
    ("Browser console shows 50 JavaScript errors. App very slow to respond.", "Software"),

    # ── HARDWARE ──
    ("Laptop screen flickering constantly. Sometimes goes completely black.", "Hardware"),
    ("Keyboard Q W E keys not responding. Physical damage suspected.", "Hardware"),
    ("Battery not charging even when plugged in. Shows 5% for hours.", "Hardware"),
    ("All USB ports stopped working. Cannot connect any external devices.", "Hardware"),
    ("Hard drive making clicking noise. System very slow. Need backup now.", "Hardware"),

    # ── ACCESS ──
    ("Cannot access the Finance shared folder. Getting access denied error.", "Access"),
    ("New employee cannot open any shared drives. AD group issue suspected.", "Access"),
    ("Permission revocation not working. Removed user still has admin access.", "Access"),
    ("Need write permission to the Marketing folder. Currently read-only.", "Access"),
    ("Group policy not applying. Restricted software still accessible to users.", "Access"),

    # ── BILLING ──
    ("Charged twice for last month subscription. Invoice shows $200 not $100.", "Billing"),
    ("Refund requested 2 weeks ago. Status still pending. When will it arrive?", "Billing"),
    ("Payment method expired. New credit card not being accepted by system.", "Billing"),
    ("Invoice shows wrong amount. Should be $500 but showing $750.", "Billing"),
    ("Upgraded to Enterprise plan but still being charged Standard rate.", "Billing"),

    # ── EMAIL ──
    ("Emails not sending. SMTP timeout error. Server not responding.", "Email"),
    ("Inbox not syncing on mobile. Desktop shows 100 new emails, phone shows 0.", "Email"),
    ("Email attachments not downloading. File size shows 0 bytes.", "Email"),
    ("Spam filter blocking legitimate emails from our main client.", "Email"),
    ("Calendar not accepting meeting invites. Outlook sync completely broken.", "Email"),

    # ── SECURITY ──
    ("Received suspicious phishing email asking for my password. Looks real.", "Security"),
    ("Antivirus detected 5 malware threats on my laptop. System compromised.", "Security"),
    ("Data breach alert. 500 user records may be exposed. Urgent escalation.", "Security"),
    ("SQL injection vulnerability found in the login form. Auth bypass possible.", "Security"),
    ("Ransomware on server. Files encrypted. Bitcoin ransom demanded.", "Security"),

    # ── SERVICEREQUEST ──
    ("Please create a new email account for new hire John Doe in Engineering.", "ServiceRequest"),
    ("Need a new laptop provisioned. Windows 11, 16GB RAM for developer role.", "ServiceRequest"),
    ("Request to enable MFA on my account using the authenticator app.", "ServiceRequest"),
    ("New conference room needs projector installed. Room 401.", "ServiceRequest"),
    ("Request to upgrade Office 365 license to include Teams premium.", "ServiceRequest"),

    # ── DATABASE ──
    ("Database query taking 45 seconds. Normally takes 2 seconds.", "Database"),
    ("MySQL server crashed. Cannot restart. Disk space issue suspected.", "Database"),
    ("Replication lag detected. Master 100GB ahead of slave. Thread stopped.", "Database"),
    ("Database backup failed last night. Disk full. No recent backup.", "Database"),
    ("Data corruption in transactions table. Rows showing NULL unexpectedly.", "Database"),
]

SEP = "=" * 70

async def main():
    print(SEP)
    print("  ConfiTicketAI — FINAL CONFIDENCE SCORE RANGE")
    print("  Live computation on 50 tickets across all 10 categories")
    print(SEP)

    all_scores = []
    by_category = {}

    for idx, (text, true_cat) in enumerate(TICKETS, 1):
        # --- NLP ---
        nlp_result = await nlp_service.preprocess_async(text)
        cleaned    = nlp_result["cleaned_text"]
        feats      = nlp_result["features"]

        # --- Classification ---
        clf = classifier_service.classify(
            cleaned_text=cleaned,
            user_tier="Standard",
            submission_hour=10,
            word_count=feats["word_count"],
            urgency_keyword_count=feats["urgency_keyword_count"],
            sentiment_score=0.5,
        )
        pred_cat    = clf["category"]
        model_conf  = clf["model_confidence"]
        priority    = clf["priority"]

        # --- Confidence (fixed similarity=0.75, neutral sentiment) ---
        result = confidence_service.compute(
            model_confidence       = model_conf,
            similarity_score       = 0.75,
            ticket_text            = text,
            category               = pred_cat,
            sentiment_label        = "NEUTRAL",
            sentiment_score        = 0.5,
            sla_breach_probability = 0.20,
            user_tier              = "Standard",
        )
        final_score = result["confidence_score"]
        routing     = result["routing_decision"]

        all_scores.append(final_score)
        if true_cat not in by_category:
            by_category[true_cat] = []
        by_category[true_cat].append(final_score)

        correct = "OK" if pred_cat == true_cat else "WRONG"

    # ── Per-ticket table ─────────────────────────────────────────────
    print(f"\n{'#':>3}  {'True Cat':>15}  {'Pred Cat':>15}  "
          f"{'Routing':>20}  {'Score':>7}  {'Match':>5}")
    print("-" * 70)
    for idx, (text, true_cat) in enumerate(TICKETS, 1):
        nlp_r  = await nlp_service.preprocess_async(text)
        clf    = classifier_service.classify(
            cleaned_text=nlp_r["cleaned_text"],
            user_tier="Standard", submission_hour=10,
            word_count=nlp_r["features"]["word_count"],
            urgency_keyword_count=nlp_r["features"]["urgency_keyword_count"],
            sentiment_score=0.5,
        )
        pred   = clf["category"]
        mconf  = clf["model_confidence"]
        res    = confidence_service.compute(
            model_confidence=mconf, similarity_score=0.75,
            ticket_text=text, category=pred,
            sentiment_label="NEUTRAL", sentiment_score=0.5,
            sla_breach_probability=0.20, user_tier="Standard",
        )
        score   = res["confidence_score"]
        routing = res["routing_decision"]
        match   = "YES" if pred == true_cat else "NO"
        print(f"{idx:>3}  {true_cat:>15}  {pred:>15}  {routing:>20}  {score:>7.4f}  {match:>5}")

    # ── Per-category summary ─────────────────────────────────────────
    print("\n" + SEP)
    print("  PER-CATEGORY CONFIDENCE RANGE (Standard tier, neutral sentiment)")
    print(SEP)
    print(f"{'Category':>15}  {'Min':>7}  {'Max':>7}  {'Avg':>7}  {'Routing (avg)':>20}")
    print("-" * 65)

    for cat in ["Network","Auth","Software","Hardware","Access",
                "Billing","Email","Security","ServiceRequest","Database"]:
        scores = by_category.get(cat, [])
        if not scores:
            continue
        mn  = min(scores)
        mx  = max(scores)
        avg = sum(scores) / len(scores)
        # determine routing bucket for avg
        if cat == "Security":
            routing_bucket = "ESCALATE_TO_HUMAN"
        elif avg >= settings.CONFIDENCE_HIGH_THRESHOLD:
            routing_bucket = "AUTO_RESOLVE"
        elif avg >= settings.CONFIDENCE_LOW_THRESHOLD:
            routing_bucket = "SUGGEST_TO_AGENT"
        else:
            routing_bucket = "ESCALATE_TO_HUMAN"
        print(f"{cat:>15}  {mn:>7.4f}  {mx:>7.4f}  {avg:>7.4f}  {routing_bucket:>20}")

    print("-" * 65)
    print(f"{'OVERALL':>15}  {min(all_scores):>7.4f}  {max(all_scores):>7.4f}  "
          f"{sum(all_scores)/len(all_scores):>7.4f}")

    # ── Routing threshold legend ─────────────────────────────────────
    print("\n" + SEP)
    print("  ROUTING THRESHOLDS  (from core/config.py)")
    print(SEP)
    print(f"  CONFIDENCE_HIGH_THRESHOLD  = {settings.CONFIDENCE_HIGH_THRESHOLD}  → score >= this → AUTO_RESOLVE")
    print(f"  CONFIDENCE_LOW_THRESHOLD   = {settings.CONFIDENCE_LOW_THRESHOLD}  → score >= this → SUGGEST_TO_AGENT")
    print(f"  < CONFIDENCE_LOW_THRESHOLD = < {settings.CONFIDENCE_LOW_THRESHOLD}  → ESCALATE_TO_HUMAN")
    print(f"  Security category          = always ESCALATE_TO_HUMAN (score = 0.0)")
    print(f"  SLA breach prob > {settings.SLA_BREACH_THRESHOLD}  → override → ESCALATE_TO_HUMAN")
    print(f"\n  Confidence range is ALWAYS clamped: min=0.10  max=0.95")
    print(f"  (Hard limits in confidence_service.py line: clamp(confidence, 0.10, 0.95))")

    # ── Formula reminder ─────────────────────────────────────────────
    print("\n" + SEP)
    print("  FORMULA  (weights from confidence_service.py)")
    print(SEP)
    print("  score = (model_confidence × 0.40)")
    print("        + (similarity_score  × 0.15)")
    print("        + (keyword_boost     × 0.20)")
    print("        + (text_quality      × 0.10)")
    print("        + (tier_trust        × 0.10)")
    print("        - sentiment_penalty  (0.00 – 0.20)")
    print("        - sla_penalty        (0.00 – 0.15)")
    print("        → clamped to [0.10, 0.95]")
    print(SEP)

asyncio.run(main())
