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


### Edge cases

Mitchell Hall and Union Street both had 36 people waiting, so either stop could look like the right answer. I used `>=` in the merge so the stop entered first gets priority. Mitchell Hall ranked first in the original example. When the two stops switched places in the input, Union Street ranked first instead. The counts stayed the same, which is why the test checks the stop names too.

With just one stop, there’s nothing to split or compare. The app went straight to the final ranking and recommended that stop when it had 7 people waiting. When every stop had 0 people waiting, the app kept the stops in their original order and said no extra shuttle was needed.

## DEMO Pictures
This is a test demo run that I did where I recorded the screenshots, basically, Mitchell Hall and Union Street both have 36 people waiting. Mitchell Hall was entered first, so it gets the extra shuttle.

![The two tied stops before the comparison](comparison.png)
![Mitchell Hall placed first](placement.png)
![Final shuttle ranking](ranking.png)

## Steps to Run

Use Python 3.12. In a terminal, open the folder that contains app.py

**Windows**

powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python app.py


**macOS or Linux**

sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py

Open http://127.0.0.1:7860. Enter one stop name, count per line and select **Start / apply changes**. Choose **Next** or **Previous** to follow the run, or **Final ranking** to jump ahead. After editing the text, start a new run to use the new counts.

Each run accepts 1–12 distinct stops. Use names of 1–40 characters without commas and whole counts of 0–999. Blank lines are skipped. Different capitalization and extra spaces still count as the same stop name. The size limit keeps the trace short enough to follow.

## Testing & Verification

In terms of testing, all 13 methods passed and the tests also used a standard python library. One compares 240 repeatable, tie-heavy inputs against Python's stable sort as an independent check.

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

https://cisc121-finalproject-shuttleranking.onrender.com/

In order to run this link, you need to in Render, choose New → Web Service, connect your repository, and select Python. Set the build command to pip install -r requirements.txt and the start command to python app.py. The .python-version file sets Python to version 3.12.

Before submitting, open the live app and try Next, Previous, and Final ranking. Change one count to -1 and apply the change. Check that the error message identifies the correct line, then fix the count and start again. Submit the GitHub repository link and the live Render link on OnQ.

## Author & AI Acknowledgment - Citations

**Author Billy Wang**


I used ChatGPT under the project’s Level 4 AI allowance to help plan the project, and additionally help with working through the Merge Sort logic. It also helped me design the interface so users could see which stops were being compared and why one moved first. Once the app was built, I used ChatGPT as a second test to see if the app was functional or not and run tests to verify the live app. The overall structure and problem solving was done by me as well the readme sections as required. ChatGPT also helped with the flowchart structure and setting up instructions for MacOS or Linux
I followed the CISC 121 project guidelines and used Gradio for the interface and Render to deploy the app.
