#!/usr/bin/env python3
"""
Pull public Hacker News comments from security stories, for TakeMeter.

HN has no sub-communities, so the "community" here is defined as: comments on
HN stories about security (vulnerabilities, breaches, exploits, AI security)
from the last year. Everything comes from the public Algolia HN API; no login.

    python3 fetch_hn.py                  # defaults below
    python3 fetch_hn.py --stories 50 --per-story 8 --since-days 365

Writes:
  data/hn_pool.csv        every kept comment: id, story_title, url, text
  data/reading_sample.md  40 random comments to read for Milestone 1

Usernames are dropped on purpose: the classifier only needs the text.
Standard library only.
"""
import argparse
import csv
import html
import json
import random
import re
import time
import urllib.parse
import urllib.request

API = "https://hn.algolia.com/api/v1/search"
DEFAULT_QUERIES = [
    "vulnerability", "CVE", "exploit", "zero-day", "data breach",
    "ransomware", "supply chain attack", "prompt injection", "AI security",
]


def get(params):
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "takemeter-coursework"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def clean(raw):
    """HN comment HTML -> plain text, paragraphs kept as blank lines."""
    t = raw or ""
    t = re.sub(r"<p>", "\n\n", t)
    t = re.sub(r"<pre><code>(.*?)</code></pre>", r"\n\1\n", t, flags=re.S)
    t = re.sub(r'<a href="([^"]+)"[^>]*>.*?</a>', r"\1", t, flags=re.S)
    t = re.sub(r"<[^>]+>", "", t)
    t = html.unescape(t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--query", action="append", help="story search term (repeatable)")
    ap.add_argument("--since-days", type=int, default=365)
    ap.add_argument("--stories", type=int, default=40, help="max stories to pull from")
    ap.add_argument("--min-comments", type=int, default=30)
    ap.add_argument("--per-story", type=int, default=10,
                    help="max comments per story, so no single thread dominates")
    ap.add_argument("--min-words", type=int, default=3)
    ap.add_argument("--sample", type=int, default=40)
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    rng = random.Random(a.seed)
    since = int(time.time()) - a.since_days * 86400

    stories = {}
    for q in a.query or DEFAULT_QUERIES:
        res = get({"query": q, "tags": "story", "hitsPerPage": 30,
                   "numericFilters": f"created_at_i>{since},num_comments>{a.min_comments}"})
        for h in res.get("hits", []):
            stories.setdefault(h["objectID"], h.get("title") or "")
        time.sleep(0.3)
    story_ids = list(stories)
    rng.shuffle(story_ids)
    story_ids = story_ids[: a.stories]
    print(f"{len(stories)} matching stories; pulling comments from {len(story_ids)}")

    rows, seen = [], set()
    for sid in story_ids:
        res = get({"tags": f"comment,story_{sid}", "hitsPerPage": 300})
        cands = []
        for h in res.get("hits", []):
            text = clean(h.get("comment_text"))
            if h["objectID"] in seen or len(text.split()) < a.min_words:
                continue
            cands.append({"id": h["objectID"], "story_title": stories[sid],
                          "url": f"https://news.ycombinator.com/item?id={h['objectID']}",
                          "text": text})
        rng.shuffle(cands)
        for c in cands[: a.per_story]:
            seen.add(c["id"])
            rows.append(c)
        time.sleep(0.3)

    with open("data/hn_pool.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "story_title", "url", "text"])
        w.writeheader()
        w.writerows(rows)

    sample = rng.sample(rows, min(a.sample, len(rows)))
    with open("data/reading_sample.md", "w", encoding="utf-8") as f:
        f.write("# Reading sample (Milestone 1)\n\nRead these before designing any "
                "labels. Note what makes some feel more substantial than others.\n\n")
        for i, r in enumerate(sample, 1):
            f.write(f"---\n\n### R{i:02d} · {r['story_title']}\n<{r['url']}>\n\n{r['text']}\n\n")
    print(f"wrote {len(rows)} comments to data/hn_pool.csv, "
          f"{len(sample)} to data/reading_sample.md")


if __name__ == "__main__":
    main()
