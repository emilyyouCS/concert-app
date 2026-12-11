"""Concert Companion Finder: a small BM25 search app."""

import json
import re
from pathlib import Path

from flask import Flask, render_template, request
from rank_bm25 import BM25Okapi


folder = Path(__file__).resolve().parent
data = json.loads((folder / "data.json").read_text(encoding="utf-8"))
concerts = data["concerts"]
profiles = data["profiles"]
concert_ids = {concert["id"] for concert in concerts}
stopwords = set("a an and are as at be by for from i im in is it me my of on or the to with".split())


def tokenize(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [word for word in words if word not in stopwords]


# Each profile's interests and preferences form one searchable document.
documents = [tokenize(p["interests"] + " " + p["preferences"]) for p in profiles]
index = BM25Okapi(documents, k1=1.5, b=0.75)


def find_matches(concert_id, query):
    tokens = tokenize(query)
    if not tokens:
        return []

    scores = index.get_scores(tokens)
    matches = []
    for profile, score in zip(profiles, scores):
        if profile["concert_id"] == concert_id and score > 0:
            matches.append((float(score), profile))

    matches.sort(key=lambda match: (-match[0], match[1]["id"]))
    return [profile for score, profile in matches[:5]]


app = Flask(__name__)


@app.get("/")
def home():
    concert_id = request.args.get("concert", concerts[0]["id"])
    query = request.args.get("q", "").strip()
    searched = "q" in request.args
    results = []
    error = ""

    if concert_id not in concert_ids:
        error = "Please select a concert from the list."
    elif searched:
        if not query:
            error = "Enter some music interests or concert preferences."
        elif len(query) > 300:
            error = "Please keep your search to 300 characters or fewer."
        else:
            results = find_matches(concert_id, query)

    return render_template(
        "index.html", concerts=concerts, concert_id=concert_id,
        query=query, searched=searched, results=results, error=error,
    ), 400 if error else 200


if __name__ == "__main__":
    app.run(debug=False)
