"""Build the visual panel for one step of a run."""

from html import escape


def show_group(label, stops, stage):
    heading = f"<h3>{label}</h3>"
    if not stops:
        return heading + '<p class="empty">Empty</p>'

    cards = []
    for position, stop in enumerate(stops):
        mark = ""
        style = ""
        if stage == "Compare" and label != "Merged so far" and position == 0:
            mark, style = "Front", "compare"
        if stage == "Place" and label == "Merged so far" and position == len(stops) - 1:
            mark, style = "Just placed", "placed"
        badge = f"<small>{mark}</small>" if mark else ""
        cards.append(
            f'<li class="ticket {style}"><span>{escape(stop.name)}</span>'
            f'<b>{stop.crowd}</b>{badge}</li>'
        )
    return heading + '<ul class="queue">' + "".join(cards) + "</ul>"


def show_ranking(stops):
    rows = []
    largest = max(stops[0].crowd, 1)
    for position, stop in enumerate(stops, start=1):
        width = 100 * stop.crowd / largest
        rows.append(
            f'<li><span class="rank">{position:02}</span><strong>{escape(stop.name)}</strong>'
            f'<span class="track" aria-hidden="true"><i style="width:{width:.1f}%"></i></span>'
            f'<span class="people">{stop.crowd} waiting</span></li>'
        )
    return '<h3>Dispatch order</h3><ol class="ranks">' + "".join(rows) + "</ol>"


def show_step(steps, index):
    step = steps[index]
    if step.title == "Final ranking":
        content = show_ranking(step.rows[0][1])
    else:
        content = "".join(show_group(label, stops, step.title) for label, stops in step.rows)
    return (
        '<section class="board" aria-live="polite">'
        f'<div class="counter">MERGE SORT <span>Step {index + 1} of {len(steps)}</span></div>'
        f'<h2>{escape(step.title)}</h2><p class="note">{escape(step.note)}</p>'
        f'{content}</section>'
    )


def show_error(message):
    return ('<section class="board issue" role="alert"><h2>Check your stops</h2>'
            f'<p class="note">{escape(message)}</p></section>')
