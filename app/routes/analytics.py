from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Payment, Plan, Subscription, UsageEvent, User

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/total-users")
def total_users(db: Session = Depends(get_db)):
    count = db.query(func.count(User.id)).scalar()
    return {"total_users": count}


@router.get("/revenue")
def total_revenue(db: Session = Depends(get_db)):
    revenue = (
        db.query(func.coalesce(func.sum(Payment.amount), 0))
        .filter(Payment.status == "paid")
        .scalar()
    )

    return {"total_revenue": float(revenue)}


@router.get("/active-mrr")
def active_mrr(db: Session = Depends(get_db)):
    mrr = (
        db.query(func.coalesce(func.sum(Plan.monthly_price), 0))
        .join(Subscription, Subscription.plan_id == Plan.id)
        .filter(Subscription.status == "active")
        .scalar()
    )

    return {"active_mrr": float(mrr)}


@router.get("/users-by-country")
def users_by_country(db: Session = Depends(get_db)):
    rows = (
        db.query(User.country, func.count(User.id).label("total_users"))
        .group_by(User.country)
        .order_by(func.count(User.id).desc())
        .all()
    )

    return [
        {"country": country, "total_users": total_users}
        for country, total_users in rows
    ]


@router.get("/most-active-users")
def most_active_users(db: Session = Depends(get_db)):
    rows = (
        db.query(User.full_name, func.count(UsageEvent.id).label("total_events"))
        .join(UsageEvent, UsageEvent.user_id == User.id)
        .group_by(User.full_name)
        .order_by(func.count(UsageEvent.id).desc())
        .all()
    )

    return [
        {"full_name": full_name, "total_events": total_events}
        for full_name, total_events in rows
    ]