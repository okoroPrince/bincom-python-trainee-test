import random
import statistics
import os

# Check if psycopg2 is available for PostgreSQL
try:
    import psycopg2
    HAS_PSYCOPG2 = True
except ImportError:
    HAS_PSYCOPG2 = False

# Raw color data from the HTML table (typos cleaned: BLEW -> BLUE, ARSH -> ASH)
rows = [
    "GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, BLUE, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN",
    "ASH, BROWN, GREEN, BROWN, BLUE, BLUE, BLUE, PINK, PINK, ORANGE, ORANGE, RED, WHITE, BLUE, WHITE, WHITE, BLUE, BLUE, BLUE",
    "GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, RED, YELLOW, ORANGE, RED, ORANGE, RED, BLUE, BLUE, WHITE, BLUE, BLUE, WHITE, WHITE",
    "BLUE, BLUE, GREEN, WHITE, BLUE, BROWN, PINK, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN",
    "GREEN, WHITE, GREEN, BROWN, BLUE, BLUE, BLACK, WHITE, ORANGE, RED, RED, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, WHITE",
]

colors = [c.strip().upper() for row in rows for c in row.split(",")]
freq = {c: colors.count(c) for c in set(colors)}
counts = list(freq.values())

# 1. Which color of shirt is the mean color?
avg_freq = statistics.mean(counts)
mean_color = min(freq, key=lambda c: abs(freq[c] - avg_freq))
print("1. Mean color:", mean_color)

# 2. Which color is mostly worn throughout the week?
most_worn = max(freq, key=freq.get)
print("2. Most worn color:", most_worn)

# 3. Which color is the median?
median_color = sorted(colors)[len(colors) // 2]
print("3. Median color:", median_color)

# 4. BONUS: Variance of the colors
print("4. Variance:", round(statistics.variance(counts), 2))

# 5. BONUS: Probability that a randomly chosen color is red
red_prob = freq.get("RED", 0) / len(colors)
print(f"5. Probability of RED: {freq.get('RED', 0)}/{len(colors)} = {red_prob:.4f}")

# 6. Save the colours and their frequencies in PostgreSQL
def save_to_postgresql(color_freq):
    if not HAS_PSYCOPG2:
        print("6. PostgreSQL: psycopg2 is not installed (pip install psycopg2-binary). Skipping DB write.")
        return

    dbname = os.getenv("PGDATABASE", "bincom_db")
    user = os.getenv("PGUSER", "postgres")
    password = os.getenv("PGPASSWORD")
    host = os.getenv("PGHOST", "localhost")
    port = os.getenv("PGPORT", "5432")

    if not password:
        print("6. PostgreSQL: PGPASSWORD is not set. Skipping DB write.")
        return

    conn = None
    try:
        conn = psycopg2.connect(
            dbname=dbname,
            user=user,
            password=password,
            host=host,
            port=port,
        )
        with conn:
            with conn.cursor() as cur:
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS shirt_colors (
                        color VARCHAR(30) PRIMARY KEY,
                        frequency INTEGER NOT NULL
                    )
                """)
                for color, count in color_freq.items():
                    cur.execute(
                        """
                        INSERT INTO shirt_colors (color, frequency)
                        VALUES (%s, %s)
                        ON CONFLICT (color) DO UPDATE SET frequency = EXCLUDED.frequency
                        """,
                        (color, count),
                    )
        print(f"6. PostgreSQL: Saved color frequencies to {dbname}.shirt_colors.")
    except Exception as exc:
        print(f"6. PostgreSQL: Could not connect/save ({exc}).")
    finally:
        if conn is not None:
            conn.close()

save_to_postgresql(freq)

# 7. BONUS: Recursive searching algorithm for a number in a list
def recursive_search(numbers, target, index=0):
    if index >= len(numbers):
        return -1
    if numbers[index] == target:
        return index
    return recursive_search(numbers, target, index + 1)

numbers = [4, 12, 7, 19, 25, 3, 15, 42]
target = int(input("7. Enter a number to search for: "))
found_idx = recursive_search(numbers, target)
print("Found at index: " if found_idx != -1 else "   Not found ", found_idx if found_idx != -1 else "")

# 8. Random 4-digit binary number (0s and 1s) converted to base 10
binary_num = "".join(random.choice("01") for _ in range(4))
print(f"8. Binary: {binary_num} -> Base 10: {int(binary_num, 2)}")

# 9. Sum of the first 50 Fibonacci sequence numbers
a, b = 0, 1
fib_sum = 0
for _ in range(50):
    fib_sum += a
    a, b = b, a + b
print("9. Sum of first 50 Fibonacci numbers:", fib_sum)

# Sequence check: every 3 consecutive 1s -> 1, else 0
seq = "0101101011101011011101101000111"
output = []
ones_count = 0
for bit in seq:
    if bit == "1":
        ones_count += 1
        if ones_count == 3:
            output.append("1")
            ones_count = 0
        else:
            output.append("0")
    else:
        ones_count = 0
        output.append("0")
print("Sequence output:", "".join(output))