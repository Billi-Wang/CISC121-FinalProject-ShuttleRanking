"""Run the shuttle stop simulation with Gradio."""

import os
from pathlib import Path

import gradio as gr

from ranking import EXAMPLE, build_steps
from view import show_error, show_step


def display(steps, index):
    if not steps:
        return (gr.skip(),) * 6
    index = max(0, min(index, len(steps) - 1))
    more_steps = index < len(steps) - 1
    return (steps, index, show_step(steps, index), gr.Button(interactive=index > 0),
            gr.Button(interactive=more_steps), gr.Button(interactive=more_steps))


def start_run(text):
    try:
        steps = build_steps(text)
    except ValueError as error:
        return ([], 0, show_error(str(error)), gr.Button(interactive=False),
                gr.Button(interactive=False), gr.Button(interactive=False))
    return display(steps, 0)


def previous_step(steps, index):
    return display(steps, index - 1)


def next_step(steps, index):
    return display(steps, index + 1)


def final_step(steps):
    return display(steps, len(steps) - 1)


def make_app():
    first_run = build_steps(EXAMPLE)
    css = Path(__file__).with_name("style.css").read_text(encoding="utf-8")
    with gr.Blocks(title="Shuttle Stop Crowd Ranking", css=css) as app:
        gr.Markdown("# Shuttle Stop Crowd Ranking\nOne extra shuttle is available. Which campus stop should get it?")
        stop_input = gr.Textbox(value=EXAMPLE, label="Stops and crowd estimates", lines=4,
                                info="Enter one stop per line as name, count. Use 1–12 stops and counts from 0 to 999.")
        start = gr.Button("Start / apply changes", variant="primary")
        gr.Markdown("On a **Compare** step, pick the stop you think will move. Press **Next** to check.")
        panel = gr.HTML(show_step(first_run, 0))
        with gr.Row():
            back = gr.Button("Previous", interactive=False)
            forward = gr.Button("Next")
            finish = gr.Button("Final ranking")

        # Each visitor keeps their own run and position when moving back and forth.
        steps = gr.State(first_run)
        index = gr.State(0)
        outputs = [steps, index, panel, back, forward, finish]
        start.click(start_run, stop_input, outputs, api_name=False, concurrency_id="controls")
        back.click(previous_step, [steps, index], outputs, api_name=False, concurrency_id="controls")
        forward.click(next_step, [steps, index], outputs, api_name=False, concurrency_id="controls")
        finish.click(final_step, steps, outputs, api_name=False, concurrency_id="controls")
    return app


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "7860"))
    make_app().launch(server_name="0.0.0.0", server_port=port)
