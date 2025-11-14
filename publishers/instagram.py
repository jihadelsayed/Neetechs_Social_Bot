from db import Post
from datetime import datetime

# TODO: you'll import requests and use Meta Graph API here

def publish_instagram(post: Post) -> bool:
    """
    Return True if success, False if fail.
    Implement Meta API:
      1) Upload media (image/video) or text
      2) Publish container
    For now, just print.
    """
    print(f"[IG] Would post: {post.content[:80]}...")
    # If using real API: handle HTTP calls, errors, etc.
    return True
