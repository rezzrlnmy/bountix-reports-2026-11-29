"""Shared comparative rubric for the six monetisation pathways."""

W_BASE = {"stability": 0.45, "margin": 0.30, "accessibility": 0.25}
W_EQUAL = {"stability": 1 / 3, "margin": 1 / 3, "accessibility": 1 / 3}
W_MARGIN = {"stability": 0.30, "margin": 0.50, "accessibility": 0.20}

# Pathway: (stability, margin, accessibility)
RATINGS = {
    "Brand advertising and sponsored content": (3, 3, 4),
    "Direct membership and subscriptions": (4, 4, 3),
    "Merchandise and pre-sold goods": (2, 2, 2),
    "Direct licensing and rights": (2, 4, 2),
    "Live experiences and events": (2, 2, 3),
    "Education, training and professional services": (4, 5, 4),
}

ORDER = list(RATINGS.keys())


def score(r, w):
    return round(r[0] * w["stability"] + r[1] * w["margin"] + r[2] * w["accessibility"], 2)


def matrix():
    rows = []
    for name in ORDER:
        r = RATINGS[name]
        rows.append([name, r[0], r[1], r[2], score(r, W_BASE), score(r, W_EQUAL), score(r, W_MARGIN)])
    rows.sort(key=lambda x: -x[4])
    return rows


if __name__ == "__main__":
    for row in matrix():
        print(row)
    print("n:", len(ORDER))