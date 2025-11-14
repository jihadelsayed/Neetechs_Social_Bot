# Neetechs Social Bot

An automated social media posting engine for the **Neetechs** brand.

This bot: - Generates content using the OpenAI API - Stores posts in a
SQLite DB - Publishes automatically to multiple platforms - Runs on a
schedule via cron on Linux

Fully customizable and expandable.

------------------------------------------------------------------------

## 1. Requirements

-   Linux server (Ubuntu recommended)
-   Python 3.10+
-   git
-   OpenAI API key
-   (Later) API keys for Instagram (Meta), X/Twitter, YouTube, LinkedIn

------------------------------------------------------------------------

## 2. Clone the Repo

``` bash
git clone https://github.com/YOUR_USERNAME/neetechs-social-bot.git
cd neetechs-social-bot
```

------------------------------------------------------------------------

## 3. Virtual Environment

``` bash
python3 -m venv venv
source venv/bin/activate
```

------------------------------------------------------------------------

## 4. Install Dependencies

``` bash
pip install -r requirements.txt
```

------------------------------------------------------------------------

## 5. Environment Variables

Create `.env`:

``` env
OPENAI_API_KEY=
FB_PAGE_ACCESS_TOKEN=
FB_IG_BUSINESS_ID=
X_API_KEY=
X_API_SECRET=
X_ACCESS_TOKEN=
X_ACCESS_SECRET=
```

------------------------------------------------------------------------

## 6. Initialize Database

``` bash
python -c "from db import init_db; init_db()"
```

------------------------------------------------------------------------

## 7. Test Locally

``` bash
python run_cycle.py
```

------------------------------------------------------------------------

## 8. Set Up Cron

``` cron
*/10 * * * * cd /home/youruser/neetechs-social-bot && /home/youruser/neetechs-social-bot/venv/bin/python run_cycle.py >> log.txt 2>&1
```

------------------------------------------------------------------------

## 9. Platform Publishers

Edit files under `publishers/` and replace placeholders with real API
calls.

------------------------------------------------------------------------

## 10. Logs

``` bash
cat log.txt
```
