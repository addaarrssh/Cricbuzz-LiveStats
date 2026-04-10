import os
from typing import Any

import requests


API_URL = "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/live"


def fetch_live_matches() -> tuple[list[dict[str, Any]], str]:
    api_key = os.getenv("CRICBUZZ_API_KEY")
    api_host = os.getenv("CRICBUZZ_API_HOST", "cricbuzz-cricket.p.rapidapi.com")

    if not api_key:
        return [], "API key not found. Showing local match data instead."

    headers = {
        "X-RapidAPI-Key": api_key,
        "X-RapidAPI-Host": api_host,
    }

    try:
        response = requests.get(API_URL, headers=headers, timeout=15)
        response.raise_for_status()
        payload = response.json()
    except Exception as exc:
        return [], f"Live request failed: {exc}"

    match_items = []
    for match_type in payload.get("typeMatches", []):
        for series_wrapper in match_type.get("seriesMatches", []):
            series_data = series_wrapper.get("seriesAdWrapper")
            if not series_data:
                continue
            for match in series_data.get("matches", []):
                info = match.get("matchInfo", {})
                teams = info.get("team1", {}).get("teamName", ""), info.get("team2", {}).get("teamName", "")
                match_items.append(
                    {
                        "series": series_data.get("seriesName", ""),
                        "match_desc": info.get("matchDesc", ""),
                        "status": info.get("status", ""),
                        "team1": teams[0],
                        "team2": teams[1],
                        "venue": info.get("venueInfo", {}).get("ground", ""),
                    }
                )

    return match_items, "Live data loaded."


def filter_ipl_matches(matches: list[dict[str, Any]]) -> list[dict[str, Any]]:
    ipl_keywords = [
        "indian premier league",
        "ipl",
    ]

    filtered_matches = []
    for match in matches:
        combined_text = " ".join(
            [
                str(match.get("series", "")),
                str(match.get("match_desc", "")),
                str(match.get("team1", "")),
                str(match.get("team2", "")),
            ]
        ).lower()

        if any(keyword in combined_text for keyword in ipl_keywords):
            filtered_matches.append(match)

    return filtered_matches


def fetch_match_scorecard(match_id: str) -> tuple[dict[str, Any], str]:
    api_key = os.getenv("CRICBUZZ_API_KEY")
    api_host = os.getenv("CRICBUZZ_API_HOST", "cricbuzz-cricket.p.rapidapi.com")

    if not api_key:
        return {}, "API key not found. Add your RapidAPI key in Terminal first."

    headers = {
        "x-rapidapi-key": api_key,
        "x-rapidapi-host": api_host,
        "Content-Type": "application/json",
    }

    try:
        response = requests.get(
            f"https://{api_host}/mcenter/v1/{match_id}/hscard",
            headers=headers,
            timeout=15,
        )
        response.raise_for_status()
        payload = response.json()
    except Exception as exc:
        return {}, f"Scorecard request failed: {exc}"

    return payload, f"Scorecard loaded for match id {match_id}."
