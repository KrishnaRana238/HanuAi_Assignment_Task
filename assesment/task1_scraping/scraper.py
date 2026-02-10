import os
import json
import uuid
from datetime import datetime
from bs4 import BeautifulSoup
from django.conf import settings
from .models import Review


def scrape_from_html():
    file_path = os.path.join(
        settings.BASE_DIR,
        "task1_scraping",
        "data",
        "icemaker2.html"
    )

    with open(file_path, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f, "html.parser")

    saved = 0

    # BestBuy stores reviews in JSON inside script tags
    scripts = soup.find_all("script")

    for script in scripts:
        if not script.string:
            continue

        text = script.string

        if '"reviewBody"' not in text:
            continue

        try:
            data = json.loads(text)
        except:
            continue

        # handle list or single object
        items = data if isinstance(data, list) else [data]

        for item in items:
            review_text = item.get("reviewBody")
            rating = item.get("reviewRating", {}).get("ratingValue")

            if not review_text or not rating:
                continue

            Review.objects.get_or_create(
                review_id=str(uuid.uuid4()),
                title=item.get("name", "User Review"),
                review_text=review_text.strip(),
                rating=int(float(rating)),
                reviewer_name=item.get("author", {}).get("name", "Anonymous"),
                review_date=datetime.now().date(),
            )

            saved += 1

    print(f"Saved {saved} reviews from HTML")
