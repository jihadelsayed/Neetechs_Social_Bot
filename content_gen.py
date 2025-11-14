import os
from datetime import datetime
from openai import OpenAI
from config import OPENAI_API_KEY
from db import SessionLocal, Post

client = OpenAI(api_key=OPENAI_API_KEY)

BASE_INSTRUCTIONS = """
You are the content engine for Neetechs, a tech brand focused on programming, AI, web dev, and practical tutorials.
Tone: direct, helpful, slightly playful, no cringe motivational fluff.
Audience: beginners to intermediate devs.
Return only raw text for the caption, no markdown, no emojis unless asked.
"""

def build_prompt_for_post(post: Post) -> str:
    # You can get smarter here: look at day of week, previous content, etc.
    now = datetime.now()
    if post.platform == "instagram":
        return f"""{BASE_INSTRUCTIONS}

Generate an Instagram caption about a short coding or AI tip that a student developer can implement today.
Include:
- Hook in first line.
- 2–4 short lines of explanation.
- Then 5–8 relevant hashtags at the end.

Today is {now:%A}. Make it feel timely but evergreen.
"""
    elif post.platform == "x":
        return f"""{BASE_INSTRUCTIONS}

Generate a short X (Twitter) post with a spicy but helpful programming/AI opinion.
Max 240 characters.
No hashtags except at most 2, if absolutely needed.
"""
    else:
        return BASE_INSTRUCTIONS + "\nGenerate a generic useful dev tip."

def fill_missing_content():
    session = SessionLocal()
    posts = session.query(Post).filter(
        Post.status == "planned",
        (Post.content == None) | (Post.content == "")
    ).all()

    for post in posts:
        prompt = build_prompt_for_post(post)
        resp = client.chat.completions.create(
            model="gpt-4.1-mini", # gpt-5.1
            messages=[
                {"role": "system", "content": BASE_INSTRUCTIONS},
                {"role": "user", "content": prompt}
            ]
        )
        caption = resp.choices[0].message.content.strip()
        post.content = caption

    session.commit()
    session.close()
