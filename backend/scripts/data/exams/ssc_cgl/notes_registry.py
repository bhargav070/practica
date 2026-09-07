"""
SSC CGL notes registry — re-exports ALL_SSC_NOTES for seeding.

Keyed by (subject_name, topic_name). Does not touch UPSC notes_registry.
"""

from __future__ import annotations

from data.exams.ssc_cgl.notes import ALL_SSC_NOTES

__all__ = ["ALL_SSC_NOTES"]
