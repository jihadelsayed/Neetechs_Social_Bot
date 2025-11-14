from datetime import datetime
from db import SessionLocal, Post, init_db
from content_plan import ensure_today_plan
from content_gen import fill_missing_content
from publishers.instagram import publish_instagram
from publishers.x_twitter import publish_x
from config import ENABLE_INSTAGRAM, ENABLE_X

def run():
    init_db()
    ensure_today_plan()
    fill_missing_content()

    now = datetime.now()
    session = SessionLocal()

    # pick posts whose time has come but not posted yet
    due_posts = session.query(Post).filter(
        Post.status == "planned",
        Post.scheduled_at <= now
    ).all()

    for post in due_posts:
        ok = False
        if post.platform == "instagram" and ENABLE_INSTAGRAM:
            ok = publish_instagram(post)
        elif post.platform == "x" and ENABLE_X:
            ok = publish_x(post)
        else:
            post.status = "failed"
            post.error_message = f"Platform {post.platform} disabled or not implemented."
            continue

        if ok:
            post.status = "posted"
            post.posted_at = now
        else:
            post.status = "failed"
            if not post.error_message:
                post.error_message = "Unknown error"

    session.commit()
    session.close()

if __name__ == "__main__":
    run()
