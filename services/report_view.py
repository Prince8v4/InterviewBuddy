"""Small, deduplicated presentation summaries for an interview report."""

import re


def _unique(items, limit=3):
    seen = set()
    result = []
    for item in items:
        if not isinstance(item, str):
            continue
        item = item.strip()
        key = re.sub(r"\W+", " ", item.casefold()).strip()
        if item and key and key not in seen:
            seen.add(key)
            result.append(item)
            if len(result) == limit:
                break
    return result


def build_report_view(interview):
    """Return scan-friendly highlights while preserving every detailed evaluation."""
    answers = interview.get("answers", [])
    strengths = []
    next_steps = []
    details = []
    weakest = None
    for answer in answers:
        evaluation = answer.get("evaluation") or {}
        strengths.extend(evaluation.get("strengths") or [])
        next_steps.extend(evaluation.get("improvement_tips") or [])
        next_steps.extend(evaluation.get("weaknesses") or [])
        next_steps.extend(evaluation.get("missing_points") or [])
        detail = {
            "strengths": _unique(evaluation.get("strengths") or []),
            "next_steps": _unique(
                (evaluation.get("improvement_tips") or [])
                + (evaluation.get("weaknesses") or [])
                + (evaluation.get("missing_points") or [])
            ),
        }
        details.append(detail)
        try:
            score = float(evaluation.get("score"))
        except (TypeError, ValueError):
            continue
        if weakest is None or score < weakest[0]:
            weakest = (score, answer.get("type") or interview.get("interview_type"))

    focus_type = weakest[1] if weakest else interview.get("interview_type", "Technical")
    if focus_type not in {"Technical", "Behavioral", "Situational"}:
        focus_type = "Technical"
    return {
        "strengths": _unique(strengths),
        "next_steps": _unique(next_steps),
        "details": details,
        "focus_type": focus_type,
    }
