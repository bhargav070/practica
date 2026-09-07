"""
Registry of all chapter notes keyed by (subject_name, topic_name).

Base notes + deep-dive supplements are merged at import time.
"""

from __future__ import annotations

from data.current_affairs_notes import CURRENT_AFFAIRS_NOTES
from data.depth_economy import ECONOMY_DEPTH
from data.depth_environment import ENVIRONMENT_DEPTH
from data.depth_geography import GEOGRAPHY_DEPTH
from data.depth_history import HISTORY_DEPTH
from data.depth_pass2 import (
    CURRENT_AFFAIRS_DEPTH2,
    ECONOMY_DEPTH2,
    ENVIRONMENT_DEPTH2,
    GEOGRAPHY_DEPTH2,
    HISTORY_DEPTH2,
    POLITY_DEPTH2,
    SCIENCE_DEPTH2,
)
from data.depth_polity import POLITY_DEPTH
from data.depth_science_ca import CURRENT_AFFAIRS_DEPTH, SCIENCE_DEPTH
from data.economy_notes import ECONOMY_NOTES
from data.environment_notes import ENVIRONMENT_NOTES
from data.geography_notes import GEOGRAPHY_NOTES
from data.history_notes import HISTORY_NOTES
from data.notes_gaps_polity import POLITY_GAP_NOTES
from data.notes_gaps_rest import (
    CURRENT_AFFAIRS_GAP_NOTES,
    ECONOMY_GAP_NOTES,
    ENVIRONMENT_GAP_NOTES,
    GEOGRAPHY_GAP_NOTES,
    HISTORY_GAP_NOTES,
    SCIENCE_GAP_NOTES,
)
from data.notes_lib import merge_depth
from data.polity_notes import POLITY_NOTES
from data.science_notes import SCIENCE_NOTES


def _stack(base: dict, depth_a: dict, depth_b: dict, minutes: int) -> dict:
    mid = merge_depth(base, depth_a, extra_minutes=minutes, section_title="Go deeper")
    return merge_depth(mid, depth_b, extra_minutes=minutes, section_title="Exam lens")


SUBJECT_NOTE_MAP: dict[str, dict] = {
    "Polity": {**_stack(POLITY_NOTES, POLITY_DEPTH, POLITY_DEPTH2, minutes=10), **POLITY_GAP_NOTES},
    "History": {**_stack(HISTORY_NOTES, HISTORY_DEPTH, HISTORY_DEPTH2, minutes=10), **HISTORY_GAP_NOTES},
    "Geography": {**_stack(GEOGRAPHY_NOTES, GEOGRAPHY_DEPTH, GEOGRAPHY_DEPTH2, minutes=10), **GEOGRAPHY_GAP_NOTES},
    "Economy": {**_stack(ECONOMY_NOTES, ECONOMY_DEPTH, ECONOMY_DEPTH2, minutes=10), **ECONOMY_GAP_NOTES},
    "Environment": {
        **_stack(ENVIRONMENT_NOTES, ENVIRONMENT_DEPTH, ENVIRONMENT_DEPTH2, minutes=10),
        **ENVIRONMENT_GAP_NOTES,
    },
    "Science & Tech": {**_stack(SCIENCE_NOTES, SCIENCE_DEPTH, SCIENCE_DEPTH2, minutes=10), **SCIENCE_GAP_NOTES},
    "Current Affairs": {
        **_stack(CURRENT_AFFAIRS_NOTES, CURRENT_AFFAIRS_DEPTH, CURRENT_AFFAIRS_DEPTH2, minutes=8),
        **CURRENT_AFFAIRS_GAP_NOTES,
    },
}


def all_notes_entries() -> dict[tuple[str, str], dict]:
    entries: dict[tuple[str, str], dict] = {}
    for subject_name, notes_by_topic in SUBJECT_NOTE_MAP.items():
        for topic_name, payload in notes_by_topic.items():
            entries[(subject_name, topic_name)] = payload
    return entries


ALL_NOTES = all_notes_entries()
