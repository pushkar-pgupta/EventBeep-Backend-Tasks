"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    # FIX: lowercase before the alias lookup. The table keys are lowercase, so
    # "Bangalore" / "Gurgaon" were missed. Fallback .title() still handles "PUNE" -> "Pune".
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    # FIX: use the smallest number, not the last. "0-2 yrs" -> 0 and "1-3 years" -> 1
    # (was 2 and 3), which wrongly dropped fresher posts from the feed.
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (j["company"].strip().lower(),
            j["title"].strip().lower(),
            normalize_city(j["city"]).lower(),
            )
        # FIX: build the duplicate key case-insensitively and with the cleaned city,
        # so "Data Analyst"/"DATA ANALYST" and "Pune"/"pune" count as the same post.
        # The url is left out on purpose, so tracking params like ?utm_source are ignored.
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter the feed by city and/or title text. Newest posts first."""
    if fresher_only:
        results = fresher_feed(jobs)  # dedupe + fresher filter + clean cities
    else:
        results = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]

    if city:
        wanted = normalize_city(city)  # "bangalore" -> "Bengaluru", "pune" -> "Pune"
        results = [j for j in results if j["city"] == wanted]

    if role_contains:
        q = role_contains.strip().lower()  # case-insensitive "contains" match on title
        results = [j for j in results if q in j["title"].lower()]

    # posted_on is YYYY-MM-DD, so plain string sorting puts the newest first
    return sorted(results, key=lambda j: j["posted_on"], reverse=True)
