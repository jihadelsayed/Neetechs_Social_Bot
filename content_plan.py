from datetime import datetime, timedelta
from db import SessionLocal, Post

def ensure_today_plan():
    """
    If there are no planned posts for today, create a plan:
    - 2 Instagram posts
    - 1 X post
    """
    session = SessionLocal()
    today = datetime.now().date()

    existing = session.query(Post).filter(
        Post.scheduled_at >= datetime(today.year, today.month, today.day),
        Post.scheduled_at < datetime(today.year, today.month, today.day) + timedelta(days=1)
    ).count()

    if existing > 0:
        session.close()
        return

    times = [
        datetime(today.year, today.month, today.day, 10, 0),
        datetime(today.year, today.month, today.day, 16, 0),
    ]

    # 2 IG posts
    for t in times:
        session.add(Post(
            platform="instagram",
            media_type="image",
            status="planned",
            scheduled_at=t
        ))

    # 1 X post
    x_time = datetime(today.year, today.month, today.day, 18, 30)
    session.add(Post(
        platform="x",
        media_type="text",
        status="planned",
        scheduled_at=x_time
    ))

    session.commit()
    session.close()
