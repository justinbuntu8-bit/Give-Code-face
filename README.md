# Give Your Code a Face: Grade Checker

**Name:**  Justin Buntu
**Cohort:** D
**Brief chosen:** Grade checker

The program takes scores for three courses. It prints each letter grade and pass or fail, then the average and an overall verdict. It rejects scores below 0 or above 100.

## How to run main.py

1. Open `main.py` in Goagle Colab
2. Click **Run**.
3. Type a score for each of the three courses and press Enter after each one.
4. Read the grades, the average and the overall verdict in the output.

## Live app

https://justinbuntu8-bit.github.io/Give-Code-face/

## Test table

Pass mark is 50. Overall is PASS only if the average is 50 or more and no course failed.

| # | Type | Inputs | Python output (Thonny) | App output |
|---|------|--------|------------------------|------------|
| 1 | Normal | 70, 80, 90 | Course 1: B - Pass<br>Course 2: A - Pass<br>Course 3: A+ - Pass<br>Average: 80.0<br>Overall: PASS | Course 1: B (Pass)<br>Course 2: A (Pass)<br>Course 3: A+ (Pass)<br>Average: 80.0<br>Overall: PASS |
| 2 | Boundary | 50, 50, 50 | Course 1: D - Pass<br>Course 2: D - Pass<br>Course 3: D - Pass<br>Average: 50.0<br>Overall: PASS | Course 1: D (Pass)<br>Course 2: D (Pass)<br>Course 3: D (Pass)<br>Average: 50.0<br>Overall: PASS |
| 3 | One course fails | 100, 100, 40 | Course 1: A+ - Pass<br>Course 2: A+ - Pass<br>Course 3: F - Fail<br>Average: 80.0<br>Overall: FAIL | Course 1: A+ (Pass)<br>Course 2: A+ (Pass)<br>Course 3: F (Fail)<br>Average: 80.0<br>Overall: FAIL |
| 4 | Mixed | 49, 85, 60 | Course 1: F - Fail<br>Course 2: A+ - Pass<br>Course 3: C - Pass<br>Average: 64.67<br>Overall: FAIL | Course 1: F (Fail)<br>Course 2: A+ (Pass)<br>Course 3: C (Pass)<br>Average: 64.67<br>Overall: FAIL |
| 5 | Bad input | -5, 80, 90 | Invalid score. Please use numbers from 0 to 100. | Invalid score. Please use numbers from 0 to 100. |

)

## Reflection

**1. What can I still recognise in the app?**
I can recognise the letter grades, the pass or fail rule at 50, the average, the overall verdict and the input check. The only change is the look: failed results show in red.

**2. Did the app ever give a different answer from my Python?**
No. All five tests gave the same results. I gave the AI a clear prompt to keep every condition, and only asked it to change the colours.

**3. Who could use this app, and what would I change?**
Students could use it to check their grades. Before sharing it, I would let them enter quiz, assignment and exam marks and calculate the total, then show pass or fail.
