# Bincom Python Trainee Developer Assessment

Python 3 solution for the Bincom Dev Center **Python Trainee Developer (Internship)** preliminary technical assessment.

## Candidate
* **Name:** Okoro Ebubechukwu Prince
* **Email:** okoroprince360@gmail.com
* **Phone:** +234 805 945 9868
* **Track:** Python Trainee Developer (Internship) — SIWES / Industrial Attachment

## Included Script
* `Okoro_Ebubechukwu_Prince_Bincom_Python_Test.py`

## What It Covers
1. **Mean color** (frequency closest to the average color count)
2. **Mode / most worn color**
3. **Median color** (sorted observations)
4. **Bonus:** Variance of color frequencies
5. **Bonus:** Probability of selecting `RED` at random
6. **PostgreSQL storage:** Creates `shirt_colors` and upserts color frequencies via `psycopg2` using environment variables
7. **Bonus:** Recursive search in a list of numbers
8. **Random 4-bit binary to base-10 conversion**
9. **Sum of the first 50 Fibonacci numbers**
10. **Sequence check:** Outputs `1` for every three consecutive `1`s, otherwise `0`

## Data Cleaning Notes
* `BLEW` normalized to `BLUE`
* `ARSH` normalized to `ASH`

## Setup & Usage
1. Install the PostgreSQL driver if running live database writes:
   ```bash
   pip install psycopg2-binary