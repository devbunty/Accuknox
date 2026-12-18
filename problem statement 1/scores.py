"""Fetch student scores from an API, print the average, and draw a bar chart.

Usage: python scores.py <API_URL>
Expected JSON: [{"name": "Asha", "score": 82}, ...]
"""
import sys

import matplotlib.pyplot as plt
import requests


def fetch_scores(url):
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    rows = [(r["name"], float(r["score"])) for r in response.json()]
    if not rows:
        raise ValueError("The API returned no scores")
    return rows


def plot(rows, average, path="scores.png"):
    names, scores = zip(*rows)
    plt.figure(figsize=(max(6, len(rows) * 0.8), 5))
    plt.bar(names, scores)
    plt.axhline(average, color="red", linestyle="--", label=f"Average: {average:.2f}")
    plt.title("Student Test Scores")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.xticks(rotation=45, ha="right")
    plt.legend()
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.show()


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python scores.py <API_URL>")
    try:
        rows = fetch_scores(sys.argv[1])
    except (requests.RequestException, ValueError, KeyError, TypeError) as exc:
        sys.exit(f"Error: {exc}")
    average = sum(score for _, score in rows) / len(rows)
    print(f"Average score: {average:.2f}")
    plot(rows, average)


if __name__ == "__main__":
    main()
