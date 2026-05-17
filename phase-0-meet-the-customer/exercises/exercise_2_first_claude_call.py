"""
Exercise 2 — Your First Claude API Call

You've seen the customer's system. Now let's make Claude look at one ticket.
This is the "hello world" of FDE work — but done in a way that actually matters.

Prerequisites:
  export ANTHROPIC_API_KEY=sk-ant-...
  pip install anthropic

Goal: Send a real ticket to Claude and get a classification back.
Understand the structure of the API request and response before adding complexity.
"""
import os
import json
import anthropic

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# This is TKT-004 — the billing dispute
SAMPLE_TICKET = {
    "id": "TKT-004",
    "customer": "Umbrella Corp",
    "subject": "Billing charge discrepancy - overcharged by $2,400",
    "body": (
        "We were charged $7,400 this month but our contract is for $5,000/month. "
        "The invoice shows 3 additional 'enterprise seats' that we never requested or approved. "
        "I need a refund and a corrected invoice immediately. Our legal team is involved."
    ),
    "priority": "critical",
}


def challenge_1_minimal_api_call():
    """
    Challenge 1 — The simplest possible Claude call.

    Send the ticket subject to Claude and ask what type of ticket it is.
    Observe the full response object — not just the text.
    """
    print("=" * 60)
    print("Challenge 1: Minimal API call")
    print("=" * 60)

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=256,
        messages=[
            {
                "role": "user",
                "content": f"What type of support ticket is this? Subject: {SAMPLE_TICKET['subject']}",
            }
        ],
    )

    print("Full response object:")
    print(f"  id          : {response.id}")
    print(f"  model       : {response.model}")
    print(f"  stop_reason : {response.stop_reason}")
    print(f"  input_tokens : {response.usage.input_tokens}")
    print(f"  output_tokens: {response.usage.output_tokens}")
    print(f"\nContent:\n  {response.content[0].text}")

    # OBSERVATION: What is the stop_reason? What does 'end_turn' mean?
    # Look at usage — how many tokens did this cost?


def challenge_2_system_prompt():
    """
    Challenge 2 — Add a system prompt to constrain the output.

    Without a system prompt, Claude writes prose. We need structured output.
    Add a system prompt that makes Claude return only a category label.

    Valid categories: billing, authentication, api, feature-request, bug, compliance, howto
    """
    print("\n" + "=" * 60)
    print("Challenge 2: System prompt for structured output")
    print("=" * 60)

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=64,
        system=(
            "You are a support ticket classifier. "
            "Respond with exactly one category label from this list: "
            "billing, authentication, api, feature-request, bug, compliance, howto. "
            "No explanation. No punctuation. Just the category."
        ),
        messages=[
            {
                "role": "user",
                "content": (
                    f"Subject: {SAMPLE_TICKET['subject']}\n"
                    f"Body: {SAMPLE_TICKET['body']}"
                ),
            }
        ],
    )

    category = response.content[0].text.strip().lower()
    print(f"Category assigned: {category}")
    print(f"Tokens used: {response.usage.input_tokens} in / {response.usage.output_tokens} out")

    # QUESTION: Does the category make sense? Could it also be 'compliance'?
    # How would you handle ambiguous tickets?


def challenge_3_full_ticket_analysis():
    """
    Challenge 3 — Ask Claude to do more in one call.

    Instead of just a category, ask for: category + suggested team + urgency reason.
    Return it as JSON so downstream code can parse it.

    This is the real FDE pattern: structured inputs → structured outputs.
    """
    print("\n" + "=" * 60)
    print("Challenge 3: Full ticket analysis as JSON")
    print("=" * 60)

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=512,
        system=(
            "You are a support ticket analyst. "
            "Analyze the ticket and respond with a JSON object containing exactly these fields:\n"
            "  category: one of [billing, authentication, api, feature-request, bug, compliance, howto]\n"
            "  team: one of [billing, engineering, legal, product, customer-success]\n"
            "  urgency_reason: one sentence explaining why this is urgent or not\n"
            "  suggested_action: one sentence on what to do first\n"
            "Respond with only the JSON object. No markdown fences, no explanation."
        ),
        messages=[
            {
                "role": "user",
                "content": (
                    f"Ticket ID: {SAMPLE_TICKET['id']}\n"
                    f"Customer: {SAMPLE_TICKET['customer']}\n"
                    f"Subject: {SAMPLE_TICKET['subject']}\n"
                    f"Body: {SAMPLE_TICKET['body']}\n"
                    f"Current priority: {SAMPLE_TICKET['priority']}"
                ),
            }
        ],
    )

    raw = response.content[0].text.strip()
    print(f"Raw output:\n{raw}\n")

    try:
        analysis = json.loads(raw)
        print("Parsed successfully:")
        for key, value in analysis.items():
            print(f"  {key}: {value}")
    except json.JSONDecodeError as e:
        print(f"Parse failed: {e}")
        print("TIP: This happens sometimes. Phase 5 covers eval + retry strategies.")

    # QUESTION: Is json.loads() reliable enough for production?
    # What happens when Claude adds a markdown fence or extra text?
    # (You'll build a robust solution in Phase 2 with structured output.)


def challenge_4_cost_awareness():
    """
    Challenge 4 — Calculate the cost of running this at SupportFlow's scale.

    SupportFlow has 12,000 tickets/day. Each ticket analysis costs ~500 input tokens
    and ~150 output tokens with Haiku. Calculate the daily cost.

    Haiku 4.5 pricing: $0.80 / 1M input tokens, $4.00 / 1M output tokens
    """
    print("\n" + "=" * 60)
    print("Challenge 4: Cost awareness at scale")
    print("=" * 60)

    daily_tickets = 12_000
    avg_input_tokens = 500
    avg_output_tokens = 150

    input_cost_per_million = 0.80
    output_cost_per_million = 4.00

    total_input = daily_tickets * avg_input_tokens
    total_output = daily_tickets * avg_output_tokens

    input_cost = (total_input / 1_000_000) * input_cost_per_million
    output_cost = (total_output / 1_000_000) * output_cost_per_million
    total_cost = input_cost + output_cost

    print(f"Daily tickets       : {daily_tickets:,}")
    print(f"Total input tokens  : {total_input:,}")
    print(f"Total output tokens : {total_output:,}")
    print(f"Input cost          : ${input_cost:.4f}")
    print(f"Output cost         : ${output_cost:.4f}")
    print(f"Total daily cost    : ${total_cost:.4f}")
    print(f"Monthly cost        : ${total_cost * 30:.2f}")

    print("\n--- Compare with Sonnet 4.6 ---")
    sonnet_input = 3.00
    sonnet_output = 15.00
    sonnet_daily = (
        (total_input / 1_000_000) * sonnet_input +
        (total_output / 1_000_000) * sonnet_output
    )
    print(f"Sonnet daily cost   : ${sonnet_daily:.4f}")
    print(f"Sonnet monthly cost : ${sonnet_daily * 30:.2f}")
    print(f"\nFDE insight: Use Haiku for classification, Sonnet for draft responses.")
    print("Right model for the right task = 10x cost reduction.")


if __name__ == "__main__":
    print("FDE Lab — Phase 0, Exercise 2: Your First Claude API Call")
    print("Make sure ANTHROPIC_API_KEY is set.\n")

    challenge_1_minimal_api_call()
    challenge_2_system_prompt()
    challenge_3_full_ticket_analysis()
    challenge_4_cost_awareness()

    print("\n" + "=" * 60)
    print("PHASE 0 EXERCISE 2 COMPLETE")
    print("You've made your first Claude API calls with real customer data.")
    print("Next: exercise_3_triage_the_queue.py")
    print("=" * 60)
