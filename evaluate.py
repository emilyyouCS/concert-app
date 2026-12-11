"""Five example searches with relevance labels to review against data.json."""

from app import find_matches


# Each tuple contains a concert ID, query, and manually assigned relevant IDs.
cases = [
    # Indie/alternative rock, early arrival, and a spot near the stage.
    ("bayou-indie", "indie rock near stage early", {"B01", "B03", "B05", "B07", "B09"}),
    # Pop music, assigned seats, and a relaxed evening.
    ("houston-pop", "pop assigned seats relaxed", {"P01", "P03", "P05", "P07", "P09"}),
    # Rock music and early arrival to watch the opening band.
    ("gulf-rock", "rock early opening band", {"R01", "R03", "R05", "R07", "R09"}),
    # Both a quiet area near the back and meeting for coffee.
    ("bayou-indie", "quiet back coffee", {"B08"}),
    # Different wording for arriving early and standing near the stage.
    ("bayou-indie", "upfront beforehand", {"B01", "B03", "B05", "B07", "B09"}),
]


if __name__ == "__main__":
    total = 0
    for number, (concert_id, query, relevant) in enumerate(cases, start=1):
        results = find_matches(concert_id, query)
        returned = [profile["id"] for profile in results]
        count = len(relevant.intersection(returned))
        precision = count / 5
        total += precision
        print(f"Q{number}: {query}")
        print(f"Results: {', '.join(returned) or '(none)'}")
        print(f"Relevant: {count}/5 | Precision@5: {precision:.2f}\n")
    print(f"Mean precision@5: {total / len(cases):.2f}")
