# Shuttle Stop Crowd Ranking with Merge Sort - CISC 121 Final

## Chosen problem

The problem that I chose was the shuttle problem. If I have one extra shuttle and four campus stops, where should I send it? My app takes a stop name and the number of people waiting, ranks all the stops from busiest to quietest, and recommends the first stop. The example uses fictional counts for four locations around Queen's and anyone can replace them with their own estimates.

## Why I chose Merge Sort

I wanted to be able to explain what happens when two stops have the same crowd. My rule is to give priority to whichever tied stop was entered first. Merge Sort makes that decision easy to see. When I combine two ranked halves, I can take the left stop whenever the counts match. The left half came earlier in the original input. Applying that rule at every merge preserves the order of all tied stops. That's what "stable" means here. I also assumed that each line gives one estimate for a distinct stop at the same point in time. The input can start in any order. A count of zero is valid. If every count is zero, the recommendation is to hold the extra shuttle.

## Problem Breakdown & Computational Thinking

Decomposition: I split the work into reading the stops, dividing the list, merging two ranked groups, and explaining the dispatch decision. In the code, I can read merge_sort to follow the splits and merge_groups to follow a single move
Pattern recognition: Whether a half has two stops or six, I use the same splitting rule. When a group reaches one stop, I can return it immediately. During a merge I only compare the two front stops because each group is already in descending order.
Abstraction: I represent each stop with two fields, name (text) and crowd (a whole number), and keep the stops in a list. I leave addresses and routes out because the dispatch rule only uses crowd size and entry order. The screen shows the two groups and the result taking shape.
Algorithm design: I wanted to actually approach this by validating the input, run Merge Sort once, and save each decision. I show the comparison and the move on separate screens so the user has a chance to predict it. At the end I use the first stop in the ranked list to explain the recommendation.

```mermaid
flowchart TD
    A["Enter stops and counts"] --> B{"Valid input?"}
    B -->|No| C["Show the input error"]
    C --> A
    B -->|Yes| D["Call Merge Sort on the list"]
    D --> E{"At most one stop?"}
    E -->|Yes| F["Return the group"]
    E -->|No| G["Call Merge Sort on each half"]
    G --> H["Merge both ranked halves and record each move"]
    H --> F
    F --> I["After the outer call, replay steps or show dispatch order"]
```


### Why one character matters

The line I would use to explain this project is if left_stop.crowd >= right_stop.crowd:. Changing it to > would still give me **36, 36, 24, 12**. But on the tie the condition would be false, the code would take the right stop, and **Union Street would get the shuttle**. A test that checked only the four numbers would pass both versions. That's why my tie test checks the **names in order**, and a separate test swaps the two tied input lines to see whether the recommendation changes.

There is a second detail I can check with **Previous**. On step 11 the merged list is empty. On step 12 it contains Mitchell Hall. I use `merged.copy()` when recording those steps because the working list keeps growing. Keeping a copy lets me revisit the empty list exactly as it looked before that move.

## Steps to Run

Use Python 3.12. In a terminal, open the folder that contains app.py

**Windows**

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python app.py
```

**macOS or Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```

Open http://127.0.0.1:7860. Enter one stop name, count per line and select **Start / apply changes**. Choose **Next** or **Previous** to follow the run, or **Final ranking** to jump ahead. After editing the text, start a new run to use the new counts.

Each run accepts 1–12 distinct stops. Use names of 1–40 characters without commas and whole counts of 0–999. Blank lines are skipped. Different capitalization and extra spaces still count as the same stop name. The size limit keeps the trace short enough to follow.

## Testing & Verification

Run python -m unittest -v from the project folder. All 13 test methods passed. The tests use the Python standard library. One compares 240 repeatable, tie-heavy inputs against Python's stable sort as an independent check.

| Case | What I expect | Recorded result |
| --- | --- | --- |
| Sample, then swap only Mitchell Hall and Union Street in the input | The counts stay the same. The earlier of the two gets the shuttle. | Mitchell Hall leads the original run. Union Street leads the swapped run. Both end at 36, 36, 24, 12. |
| One stop with 7 waiting | There is nothing to split. | The app goes from starting order to final ranking and recommends that stop. |
| Two stops with zero waiting | Keep entry order and hold the shuttle. | A and B stay in order. The output says no extra shuttle is needed. |
| A 9, B 5, C 1 entered in descending order, then in reverse | Both inputs should produce A, B, C. | Both produced A 9, B 5, C 1. |
| Follow each Compare and Place pair | One front stop moves to the merged group. Every stop is still accounted for. | Each pair preserved all stops and moved the expected front stop. |
| Blank input, negative or decimal count, missing comma, or repeated stop | Reject the run and explain the fix. | All were rejected. Invalid rows identified the line, and a duplicate also identified the original line. |
| 12 stops, then a thirteenth | Accept the first run and reject the second. | 12 stops ranked correctly. Adding one more triggered the limit. |
| 240 generated lists with repeated counts | Match the reference order, including ties, and preserve the input list. | All 240 matched and the inputs were unchanged. |

## Render Link

Deployment pending. Replace this sentence with the live Render URL after publishing.

Put the extracted files and the `screenshots` folder at the root of a GitHub repository. On Render choose **New → Web Service**, connect the repo, select Python, and use `pip install -r requirements.txt` for the build command and `python app.py` for the start command. The included `.python-version` selects Python 3.12.

Before submitting, open the public URL and try **Next**, **Previous**, and **Final ranking**. Change a count to `-1`, apply the change, and confirm the error identifies the line. Correct it and start a fresh run. Submit both the GitHub repository URL and the public Render URL on OnQ.

## Author & AI Acknowledgment - Citations

**Author:** Billy Wang, CISC 121.


I used ChatGPT under the project’s Level 4 AI allowance to help plan the project, and additionally help with working through the Merge Sort logic. It also helped me design the interface so users could see which stops were being compared and why one moved first. Once the app was built, I used ChatGPT as a second test to see if the app was functional or not and run tests to verify the live app. The overall structure and problem solving was done by me as well the readme sections as required. 
I followed the CISC 121 project guidelines and used Gradio for the interface and Render to deploy the app.
