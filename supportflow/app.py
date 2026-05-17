"""
SupportFlow - Customer Support Ticket System
The customer's existing application (before any AI integration).
"""
import json
from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="SupportFlow API",
    description="B2B SaaS customer support ticket management system",
    version="2.3.1",
)

DATA_PATH = Path(__file__).parent / "data" / "tickets.json"


def load_tickets() -> list[dict]:
    return json.loads(DATA_PATH.read_text())


def save_tickets(tickets: list[dict]) -> None:
    DATA_PATH.write_text(json.dumps(tickets, indent=2))


class TicketUpdate(BaseModel):
    status: str | None = None
    assigned_to: str | None = None
    category: str | None = None
    priority: str | None = None


@app.get("/")
def root():
    return {
        "service": "SupportFlow API",
        "version": "2.3.1",
        "tickets_today": len([t for t in load_tickets() if t["status"] == "open"]),
    }


@app.get("/tickets")
def list_tickets(status: str | None = None, priority: str | None = None):
    tickets = load_tickets()
    if status:
        tickets = [t for t in tickets if t["status"] == status]
    if priority:
        tickets = [t for t in tickets if t["priority"] == priority]
    return {"tickets": tickets, "count": len(tickets)}


@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: str):
    tickets = load_tickets()
    ticket = next((t for t in tickets if t["id"] == ticket_id), None)
    if not ticket:
        raise HTTPException(status_code=404, detail=f"Ticket {ticket_id} not found")
    return ticket


@app.patch("/tickets/{ticket_id}")
def update_ticket(ticket_id: str, update: TicketUpdate):
    tickets = load_tickets()
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            if update.status:
                ticket["status"] = update.status
            if update.assigned_to:
                ticket["assigned_to"] = update.assigned_to
            if update.category:
                ticket["category"] = update.category
            if update.priority:
                ticket["priority"] = update.priority
            save_tickets(tickets)
            return ticket
    raise HTTPException(status_code=404, detail=f"Ticket {ticket_id} not found")


@app.get("/stats")
def stats():
    tickets = load_tickets()
    priorities = {}
    categories = {}
    statuses = {}

    for t in tickets:
        priorities[t["priority"]] = priorities.get(t["priority"], 0) + 1
        cat = t["category"] or "uncategorized"
        categories[cat] = categories.get(cat, 0) + 1
        statuses[t["status"]] = statuses.get(t["status"], 0) + 1

    return {
        "total": len(tickets),
        "by_priority": priorities,
        "by_category": categories,
        "by_status": statuses,
        "uncategorized": categories.get("uncategorized", 0),
    }
