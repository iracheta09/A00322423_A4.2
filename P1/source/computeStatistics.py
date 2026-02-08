"""
computeStatistics.py
Reads a text file with one number per line (may include invalid lines),
computes: count, mean, median, mode, standard deviation, variance.
Outputs results to console and to StatisticsResults.txt.
"""
# pylint: disable=invalid-name
from __future__ import annotations
import sys
import time
from pathlib import Path
from decimal import Decimal, InvalidOperation, getcontext
getcontext().prec = 60  # helps with very large numbers (TC6/TC7)
def parse_numbers(filepath: str) -> tuple[list[Decimal], list[str]]:
    """Parse numbers (one per line). Returns (numbers, error_messages)."""
    numbers: list[Decimal] = []
    errors: list[str] = []
    with open(filepath, "r", encoding="utf-8") as f:
        for idx, raw in enumerate(f, start=1):
            s = raw.strip()
            if not s:
                # empty line -> invalid but continue
                errors.append(f"Line {idx}: empty/blank line")
                continue
            try:
                numbers.append(Decimal(s))
            except (InvalidOperation, ValueError):
                errors.append(f"Line {idx}: invalid number -> {s!r}")
    return numbers, errors
def find_input_file(filename: str) -> str:
    """
    Locates the input file in predefined directories.
    Searches in: current dir, ../tests, and absolute paths.
    Tries with and without .txt extension if needed.
    Returns the full path if found, otherwise raises FileNotFoundError.
    """
    # If it's already a valid path, use it directly
    filepath = Path(filename)
    if filepath.exists():
        return str(filepath.absolute())
    # If filename doesn't have .txt, try adding it
    if not filename.endswith('.txt'):
        filepath_txt = Path(filename + '.txt')
        if filepath_txt.exists():
            return str(filepath_txt.absolute())
    # Search in predefined directories
    script_dir = Path(__file__).parent
    search_dirs = [
        Path('.'),
        script_dir / '..' / 'tests',
    ]
    for search_dir in search_dirs:
        # Try exact filename
        candidate = search_dir / filename
        if candidate.exists():
            return str(candidate.absolute())
        # Try with .txt extension if not already present
        if not filename.endswith('.txt'):
            candidate = search_dir / (filename + '.txt')
            if candidate.exists():
                return str(candidate.absolute())
    raise FileNotFoundError(
        f"File '{filename}' not found in current dir or ../tests folder"
    )

def mean(nums: list[Decimal]) -> Decimal:
    """Calculate the arithmetic mean of a list of Decimal numbers."""
    return sum(nums) / Decimal(len(nums))

def median(nums_sorted: list[Decimal]) -> Decimal:
    """Calculate the median of a sorted list of Decimal numbers."""
    n = len(nums_sorted)
    mid = n // 2
    if n % 2 == 1:
        return nums_sorted[mid]
    return (nums_sorted[mid - 1] + nums_sorted[mid]) / Decimal(2)
def mode_value(nums: list[Decimal]) -> str:
    """
    Returns the mode as string.
    If no repeats exist, returns '#N/A'.
    Tie-breaker: first value (in file order) among the top frequencies.
    """
    freq: dict[Decimal, int] = {}
    for x in nums:
        freq[x] = freq.get(x, 0) + 1
    max_count = max(freq.values())
    if max_count <= 1:
        return "#N/A"
    # first-in-file tie-break
    for x in nums:
        if freq[x] == max_count:
            return str(x)
    return "#N/A"  # safety fallback

def variance_population(nums: list[Decimal], mu: Decimal) -> Decimal:
    """Calculate population variance given a list and mean of Decimal numbers."""
    n = Decimal(len(nums))
    return sum((x - mu) ** 2 for x in nums) / n
def format_decimal(x: Decimal, max_decimals: int = 10) -> str:
    """
    Formats Decimal in a human-friendly way:
    - Removes trailing zeros
    - Limits decimals (without scientific notation)
    """
    q = x.quantize(Decimal(1) / (Decimal(10) ** max_decimals))
    s = format(q, "f").rstrip("0").rstrip(".")
    return s if s else "0"

def main() -> int:
    """Main entry point: reads file, computes statistics, and outputs results."""
    if len(sys.argv) != 2:
        print("Usage: python computeStatistics.py <filename.txt>")
        return 2
    start = time.perf_counter()
    try:
        filepath = find_input_file(sys.argv[1])
    except FileNotFoundError as e:
        print(f"Error: {e}")
        return 1
    nums, errors = parse_numbers(filepath)
    if not nums:
        print("No valid numeric data found.")
        return 1
    nums_sorted = sorted(nums)
    mu = mean(nums)
    med = median(nums_sorted)
    mod = mode_value(nums)
    varp = variance_population(nums, mu)
    sdp = varp.sqrt()  # Decimal sqrt
    elapsed = time.perf_counter() - start
    lines = [
        f"FILE: {filepath}",
        f"COUNT: {len(nums)}",
        f"MEAN: {format_decimal(mu, 10)}",
        f"MEDIAN: {format_decimal(med, 10)}",
        f"MODE: {mod}",
        f"SD: {format_decimal(sdp, 10)}",
        f"VARIANCE: {format_decimal(varp, 10)}",
        f"ELAPSED_SECONDS: {elapsed:.6f}",
    ]
    if errors:
        lines.extend(["", "ERRORS (invalid lines; processing continued):"])
        lines.extend(errors)
    output_text = "\n".join(lines)
    print(output_text)
    with open("StatisticsResults.txt", "w", encoding="utf-8") as out:
        out.write(output_text + "\n")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
