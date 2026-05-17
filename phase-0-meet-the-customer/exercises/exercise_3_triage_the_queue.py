"""
Exercise 3 — Triage the Entire Queue with Claude

You've made one API call. Now let's process the entire ticket queue.
This is the first deliverable you'd show a customer at the end of Day 1.

Goal:
  - Fetch all open tickets from SupportFlow
  - Classify each with Claude (category + team + urgency)
  - Patch each ticket back to the API with its new category
  - Print a final triage report

This is a complete mini-pipeline. It's also where most beginners hit their
first real problems: rate limits, partial failures, inconsistent outputs.
"""
import os
import json
import time
import httpx
import anthropic

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
SUPPORTFLOW_URL = "http://localhost:8000"

SYSTEM_PROMPT = """\
You are a support ticket analyst for a B2B SaaS company.
Analyze the support ticket and return a JSON object with exactly these fields:
  category: one of [billing, authentication, api, feature-request, bug, compliance, howto]
  team: one of [billing, engineering, legal, product, customer-success]
  urgency_reason: one sentence (max 20 words)
  confidence: a number from 0.0 to 1.0

Respond with only the JSON object. No markdown. No explanation."""


def classify_ticket(ticket: dict) -> dict | None:
    """Send one ticket to Claude and return the parsed classification."""
    try:
        response = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=256,
            system=SYSTEM_PROMPT,
            messages=[
                {
                    "role": "user",
                    "content": (
                        f"Customer: {ticket['customer']}\n"
                        f"Subject: {ticket['subject']}\n"
                        f"Body: {ticket['body']}"
                    ),
                }
            ],
        )
        return json.loads(response.content[0].text.strip())
    except (json.JSONDecodeError, anthropic.APIError) as e:
        print(f"  [ERROR] {ticket['id']}: {e}")
        return None


def challenge_1_classify_all_tickets():
    """
    Challenge 1 — Run Claude over every open ticket in the queue.

    Fetch all tickets, classify each one, and print results.
    Add a small sleep between calls to stay well under rate limits.
    """
    print("=" * 60)
    print("Challenge 1: Classify all open tickets")
    print("=" * 60)

    tickets_resp = httpx.get(f"{SUPPORTFLOW_URL}/tickets", params={"status": "open"})
    tickets = tickets_resp.json()["tickets"]
    print(f"Found {len(tickets)} open tickets to classify.\n")

    results = []
    for ticket in tickets:
        print(f"Classifying {ticket['id']} — {ticket['subject'][:50]}...")
        classification = classify_ticket(ticket)
        if classification:
            results.append({"ticket": ticket, "classification": classification})
            print(f"  → {classification['category']} / {classification['team']} "
                  f"(confidence: {classification['confidence']})")
        time.sleep(0.3)  # respectful rate limiting

    return results


def challenge_2_patch_tickets_back(results: list[dict]):
    """
    Challenge 2 — Update SupportFlow with the classifications.

    For each classified ticket, PATCH the category back to the API.
    This closes the loop: Claude's output becomes actionable system state.
    """
    print("\n" + "=" * 60)
    print("Challenge 2: Patch classifications back to SupportFlow")
    print("=" * 60)

    success = 0
    failed = 0

    for result in results:
        ticket_id = result["ticket"]["id"]
        category = result["classification"]["category"]

        resp = httpx.patch(
            f"{SUPPORTFLOW_URL}/tickets/{ticket_id}",
            json={"category": category},
        )
        if resp.status_code == 200:
            print(f"  Updated {ticket_id} → {category}")
            success += 1
        else:
            print(f"  FAILED {ticket_id}: {resp.status_code}")
            failed += 1

    print(f"\nPatched: {success} success, {failed} failed")


def challenge_3_triage_report(results: list[dict]):
    """
    Challenge 3 — Generate a triage summary report.

    Aggregate the classifications into a report the SupportFlow team can act on.
    This is what you'd present in the Day 1 customer readout.
    """
    print("\n" + "=" * 60)
    print("Challenge 3: Triage report")
    print("=" * 60)

    by_category: dict[str, list] = {}
    by_team: dict[str, list] = {}
    low_confidence = []

    for result in results:
        c = result["classification"]
        ticket = result["ticket"]

        by_category.setdefault(c["category"], []).append(ticket)
        by_team.setdefault(c["team"], []).append(ticket)

        if c["confidence"] < 0.7:
            low_confidence.append((ticket, c))

    print("\nTickets by category:")
    for cat, tickets in sorted(by_category.items(), key=lambda x: -len(x[1])):
        print(f"  {cat:<20} {len(tickets)} tickets")

    print("\nTickets by team:")
    for team, tickets in sorted(by_team.items(), key=lambda x: -len(x[1])):
        print(f"  {team:<20} {len(tickets)} tickets")

    if low_confidence:
        print(f"\nLow-confidence classifications ({len(low_confidence)} tickets — needs human review):")
        for ticket, c in low_confidence:
            print(f"  {ticket['id']} — {ticket['subject'][:50]} (confidence: {c['confidence']})")

    print("\nFDE Insight:")
    print("  High confidence → auto-route to team queue.")
    print("  Low confidence  → flag for human review.")
    print("  This is the pattern for every AI triage system.")


def challenge_4_verify_with_stats():
    """
    Challenge 4 — Verify the queue is now fully categorized.

    Call /stats again. The 'uncategorized' count should now be 0.
    This is how you demo a successful integration to the customer.
    """
    print("\n" + "=" * 60)
    print("Challenge 4: Verify with /stats")
    print("=" * 60)

    stats = httpx.get(f"{SUPPORTFLOW_URL}/stats").json()
    uncategorized = stats["uncategorized"]

    print(f"Total tickets    : {stats['total']}")
    print(f"Uncategorized    : {uncategorized}")
    print(f"\nBy category:")
    for cat, count in stats["by_category"].items():
        print(f"  {cat:<20} {count}")

    if uncategorized == 0:
        print("\nSUCCESS: Every ticket now has a category.")
        print("Before AI: 0% categorized. After AI: 100% categorized.")
        print("Time taken: < 60 seconds. Manual equivalent: ~30 minutes.")
    else:
        print(f"\nWARNING: {uncategorized} tickets still uncategorized. Check the errors above.")


if __name__ == "__main__":
    print("FDE Lab — Phase 0, Exercise 3: Triage the Queue")
    print("Make sure SupportFlow is running and ANTHROPIC_API_KEY is set.\n")

    results = challenge_1_classify_all_tickets()

    if results:
        challenge_2_patch_tickets_back(results)
        challenge_3_triage_report(results)
        challenge_4_verify_with_stats()
    else:
        print("\nNo results to process. Check SupportFlow is running.")

    print("\n" + "=" * 60)
    print("PHASE 0 COMPLETE")
    print("You've built your first FDE deliverable:")
    print("  - Explored the customer's system")
    print("  - Made structured Claude API calls")
    print("  - Processed a real queue end-to-end")
    print("  - Updated system state with AI output")
    print("\nNext: phase-1-foundations/")
    print("=" * 60)
