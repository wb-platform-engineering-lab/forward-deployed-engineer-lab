"""
Exercise 1 — Explore the Customer's System

Before writing a single line of AI code, a good FDE understands the existing system.
In this exercise you will call the SupportFlow API and observe the pain points firsthand.

Prerequisites:
  - SupportFlow running: cd ../supportflow && docker compose up
  OR
  - pip install httpx && python -c "import uvicorn; ..." (see README)

Goal: Answer the discovery questions at the bottom using only API calls.
"""
import httpx

BASE_URL = "http://localhost:8000"


def challenge_1_understand_the_system():
    """
    Challenge 1 — What does SupportFlow actually do?

    Call the root endpoint and the /stats endpoint.
    Read the output and answer: what is the biggest problem you can already see?
    """
    print("=" * 60)
    print("Challenge 1: Understand the system")
    print("=" * 60)

    # TODO: Call GET / and print the response
    root = httpx.get(f"{BASE_URL}/")
    print("Root:", root.json())

    # TODO: Call GET /stats and print the response
    stats = httpx.get(f"{BASE_URL}/stats")
    print("Stats:", stats.json())

    # DISCOVERY QUESTION:
    # Look at the 'uncategorized' count in stats.
    # What percentage of tickets have no category assigned?
    # Write your answer here:
    # ANSWER: ___


def challenge_2_find_the_critical_tickets():
    """
    Challenge 2 — Triage the queue manually.

    List all open tickets. Find every critical priority ticket.
    How long would it take a human to read and triage all of these?
    """
    print("\n" + "=" * 60)
    print("Challenge 2: Find critical tickets")
    print("=" * 60)

    # TODO: Call GET /tickets?priority=critical
    response = httpx.get(f"{BASE_URL}/tickets", params={"priority": "critical"})
    tickets = response.json()["tickets"]

    print(f"Critical tickets: {len(tickets)}")
    for ticket in tickets:
        print(f"\n  [{ticket['id']}] {ticket['subject']}")
        print(f"  Customer: {ticket['customer']}")
        print(f"  Preview: {ticket['body'][:100]}...")

    # DISCOVERY QUESTION:
    # These are all blocking customer operations RIGHT NOW.
    # What information would an AI need to draft a useful first response?
    # Write your answer here:
    # ANSWER: ___


def challenge_3_read_a_ticket_in_full():
    """
    Challenge 3 — Read a ticket in full, as a support agent would.

    Fetch TKT-006 (the Okta SSO ticket) and TKT-010 (the GDPR ticket).
    Note how different they are in tone, urgency, and required action.
    """
    print("\n" + "=" * 60)
    print("Challenge 3: Read tickets in full")
    print("=" * 60)

    for ticket_id in ["TKT-006", "TKT-010"]:
        ticket = httpx.get(f"{BASE_URL}/tickets/{ticket_id}").json()
        print(f"\n--- {ticket['id']} ---")
        print(f"Subject  : {ticket['subject']}")
        print(f"Customer : {ticket['customer']}")
        print(f"Priority : {ticket['priority']}")
        print(f"Body     :\n{ticket['body']}")
        print(f"Category : {ticket['category']} (← currently null)")

    # DISCOVERY QUESTION:
    # TKT-006 needs an engineer. TKT-010 needs legal review.
    # What categories would you define for SupportFlow's ticket system?
    # Write your answer here:
    # ANSWER: ___


def challenge_4_spot_the_manual_work():
    """
    Challenge 4 — Quantify the manual work.

    Every ticket in the queue is uncategorized (category: null) and unassigned.
    Calculate: if a human takes 3 minutes to read + categorize one ticket,
    how much time per day is spent just on triage for 12,000 daily tickets?
    """
    print("\n" + "=" * 60)
    print("Challenge 4: Quantify the manual work")
    print("=" * 60)

    daily_tickets = 12_000
    minutes_per_ticket = 3
    agents_available = 15

    triage_minutes_total = daily_tickets * minutes_per_ticket
    triage_hours_total = triage_minutes_total / 60
    hours_per_agent = triage_hours_total / agents_available

    print(f"Daily tickets        : {daily_tickets:,}")
    print(f"Minutes to triage one: {minutes_per_ticket}")
    print(f"Total triage time    : {triage_hours_total:.0f} hours/day")
    print(f"Agents available     : {agents_available}")
    print(f"Hours per agent/day  : {hours_per_agent:.1f} hours (just for triage!)")

    # DISCOVERY QUESTION:
    # If AI reduced triage time per ticket from 3 minutes to 3 seconds,
    # how many agent-hours per day would be freed up?
    # Write your answer here:
    # ANSWER: ___


if __name__ == "__main__":
    print("FDE Lab — Phase 0, Exercise 1: Explore the Customer's System")
    print("Make sure SupportFlow is running at http://localhost:8000\n")

    challenge_1_understand_the_system()
    challenge_2_find_the_critical_tickets()
    challenge_3_read_a_ticket_in_full()
    challenge_4_spot_the_manual_work()

    print("\n" + "=" * 60)
    print("PHASE 0 EXERCISE 1 COMPLETE")
    print("You now understand the customer's pain.")
    print("Next: exercise_2_first_claude_call.py")
    print("=" * 60)
