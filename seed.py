from datetime import date

from app.database import SessionLocal
from app.models import Document, Payment, Plan, Subscription, UsageEvent, User


def seed():
    db = SessionLocal()

    existing_user = db.query(User).first()
    if existing_user:
        print("Database already has data. Skipping seed.")
        db.close()
        return

    users = [
        User(full_name="Mashel Odera", email="mashel@example.com", country="Kenya", role="AI Engineer"),
        User(full_name="Jane Wambui", email="jane@example.com", country="Kenya", role="Data Analyst"),
        User(full_name="Brian Otieno", email="brian@example.com", country="Kenya", role="Founder"),
        User(full_name="Amina Hassan", email="amina@example.com", country="Tanzania", role="Researcher"),
        User(full_name="Daniel Kato", email="daniel@example.com", country="Uganda", role="Product Manager"),
    ]

    db.add_all(users)
    db.flush()

    plans = [
        Plan(plan_name="Free", monthly_price=0),
        Plan(plan_name="Starter", monthly_price=19),
        Plan(plan_name="Pro", monthly_price=49),
        Plan(plan_name="Enterprise", monthly_price=199),
    ]

    db.add_all(plans)
    db.flush()

    subscriptions = [
        Subscription(user_id=1, plan_id=3, status="active", started_at=date(2026, 5, 1)),
        Subscription(user_id=2, plan_id=2, status="active", started_at=date(2026, 5, 2)),
        Subscription(user_id=3, plan_id=4, status="active", started_at=date(2026, 5, 3)),
        Subscription(user_id=4, plan_id=1, status="active", started_at=date(2026, 5, 4)),
        Subscription(user_id=5, plan_id=2, status="cancelled", started_at=date(2026, 5, 5), ended_at=date(2026, 5, 10)),
    ]

    documents = [
        Document(user_id=1, title="AI Agent Architecture Spec", file_type="pdf", word_count=4500),
        Document(user_id=1, title="RAG Evaluation Notes", file_type="docx", word_count=2200),
        Document(user_id=2, title="Sales Dashboard Requirements", file_type="xlsx", word_count=1200),
        Document(user_id=3, title="Investor Pitch Deck", file_type="pptx", word_count=1800),
        Document(user_id=4, title="Clinical Trial Summary", file_type="pdf", word_count=7000),
    ]

    payments = [
        Payment(user_id=1, amount=49, status="paid", paid_at=date(2026, 5, 1)),
        Payment(user_id=2, amount=19, status="paid", paid_at=date(2026, 5, 2)),
        Payment(user_id=3, amount=199, status="paid", paid_at=date(2026, 5, 3)),
        Payment(user_id=5, amount=19, status="failed", paid_at=date(2026, 5, 5)),
    ]

    usage_events = [
        UsageEvent(user_id=1, event_type="document_uploaded"),
        UsageEvent(user_id=1, event_type="chat_message_sent"),
        UsageEvent(user_id=1, event_type="rag_search"),
        UsageEvent(user_id=2, event_type="dashboard_viewed"),
        UsageEvent(user_id=3, event_type="payment_success"),
        UsageEvent(user_id=4, event_type="document_uploaded"),
    ]

    db.add_all(subscriptions + documents + payments + usage_events)
    db.commit()
    db.close()

    print("Database seeded successfully.")


if __name__ == "__main__":
    seed()