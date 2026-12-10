"""Rank shuttle stops and save the steps for the simulation."""

from dataclasses import dataclass
from typing import NamedTuple


EXAMPLE = "Stauffer Library, 12\nMitchell Hall, 36\nWest Campus, 24\nUnion Street, 36"
MAX_STOPS = 12


class Stop(NamedTuple):
    name: str
    crowd: int


@dataclass
class Step:
    title: str
    note: str
    rows: list[tuple[str, list[Stop]]]


def read_stops(text):
    stops = []
    first_line = {}
    for line_number, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue
        fields = line.split(",")
        if len(fields) != 2:
            raise ValueError(f"Line {line_number}: use one comma, as in West Campus, 24.")
        name = fields[0].strip()
        crowd_text = fields[1].strip()
        if not name or len(name) > 40:
            raise ValueError(f"Line {line_number}: use a stop name with 1 to 40 characters.")
        digits = crowd_text.lstrip("0") or "0"
        if not crowd_text.isascii() or not crowd_text.isdigit() or len(digits) > 3:
            raise ValueError(f"Line {line_number}: enter a whole number from 0 to 999.")

        name_key = " ".join(name.casefold().split())
        if first_line.get(name_key):
            raise ValueError(f"Line {line_number}: {name} already appears on line {first_line[name_key]}.")
        first_line[name_key] = line_number
        stops.append(Stop(name, int(digits)))
        if len(stops) > MAX_STOPS:
            raise ValueError(f"Enter at most {MAX_STOPS} stops so each step is readable.")
    if not stops:
        raise ValueError("Enter at least one stop, for example West Campus, 24.")
    return stops


def merge_groups(left, right, steps):
    merged = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        left_stop = left[left_index]
        right_stop = right[right_index]
        # Slices keep the old frame intact when the next stop moves.
        steps.append(Step(
            "Compare", "Which front stop goes into the next open spot? Choose one before pressing Next.",
            [("Left group", left[left_index:]), ("Right group", right[right_index:]),
             ("Merged so far", merged.copy())],
        ))

        # The left group came first in the input, so it wins an equal count.
        if left_stop.crowd >= right_stop.crowd:
            chosen = left_stop
            left_index += 1
        else:
            chosen = right_stop
            right_index += 1
        merged.append(chosen)

        if left_stop.crowd == right_stop.crowd:
            reason = f"Both counts are {chosen.crowd}. Take {chosen.name} from the left to keep the original order."
        else:
            reason = f"Compare {left_stop.crowd} with {right_stop.crowd}. Take {chosen.name}, with {chosen.crowd} waiting."
        steps.append(Step(
            "Place", reason,
            [("Left group", left[left_index:]), ("Right group", right[right_index:]),
             ("Merged so far", merged.copy())],
        ))

    # Only one group has stops left, and that group is already ranked.
    remaining = left[left_index:] + right[right_index:]
    merged.extend(remaining)
    steps.append(Step(
        "Finish this merge", "One group is empty. Copy the rest of the other group in order.",
        [("Remaining stops", remaining), ("Completed group", merged)],
    ))
    return merged


def merge_sort(stops, steps):
    if len(stops) <= 1:
        return stops[:]
    middle = len(stops) // 2
    left = stops[:middle]
    right = stops[middle:]
    steps.append(Step("Split", "Split this group in two. A single stop is already ranked.",
                      [("Left half", left), ("Right half", right)]))
    ranked_left = merge_sort(left, steps)
    ranked_right = merge_sort(right, steps)
    return merge_groups(ranked_left, ranked_right, steps)


def dispatch_note(ranked):
    first = ranked[0]
    if first.crowd == 0:
        return "All counts are zero. No extra shuttle is needed."
    leaders = [stop.name for stop in ranked if stop.crowd == first.crowd]
    if len(leaders) > 1:
        names = ", ".join(leaders[:-1]) + " and " + leaders[-1]
        return (f"{names} each have {first.crowd} waiting. Send the extra shuttle to "
                f"{first.name}, the first of those stops entered.")
    return f"Send the extra shuttle to {first.name}. It has the largest crowd ({first.crowd} waiting)."


def build_steps(text):
    stops = read_stops(text)
    steps = [Step("Starting order", "Each number is a crowd estimate. Follow the groups to see which stop gets the shuttle.",
                  [("Input order", stops)])]
    ranked = merge_sort(stops, steps)
    steps.append(Step("Final ranking", dispatch_note(ranked), [("Dispatch order", ranked)]))
    return steps
