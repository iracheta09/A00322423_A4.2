"""
wordCount.py
Counts word occurrences in a text file, handling invalid tokens.
Outputs results to console and to a results file.
"""
# pylint: disable=invalid-name
import sys
import os
import time


def read_words(file_path):
    """Read words from file, filtering out non-alphabetic tokens."""
    words = []
    errors = []

    with open(file_path, 'r', encoding='utf-8') as file:
        for line_no, line in enumerate(file, start=1):
            tokens = line.strip().split()

            for token in tokens:
                if token.isalpha():
                    words.append(token.lower())
                else:
                    errors.append(f"Linea {line_no}: valor invalido -> '{token}'")

    return words, errors


def count_words(words):
    """Count occurrences of each word in the list."""
    counts = {}

    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    return counts


def main():
    """Main entry point: reads file, counts words, outputs results."""
    if len(sys.argv) != 2:
        print("Uso: python wordCount.py <archivo>")
        sys.exit(1)

    test_case = sys.argv[1]
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    input_file = os.path.join(base_dir, "tests", f"{test_case}.txt")
    output_file = os.path.join(base_dir, "results", f"{test_case}_output.txt")

    start_time = time.perf_counter()

    words, errors = read_words(input_file)
    counts = count_words(words)

    elapsed_time = time.perf_counter() - start_time

    print(f"FILE: {input_file}")
    print("WORD\tCOUNT")

    for word, count in sorted(counts.items()):
        print(f"{word}\t{count}")

    print(f"\nTOTAL_WORDS: {len(words)}")
    print(f"ELAPSED_SECONDS: {elapsed_time:.6f}")

    if errors:
        print("\nERRORES (lineas invalidas; se continuo el procesamiento):")
        for error in errors:
            print(error)

    with open(output_file, 'w', encoding='utf-8') as file:
        file.write(f"FILE: {input_file}\n")
        file.write("WORD\tCOUNT\n")

        for word, count in sorted(counts.items()):
            file.write(f"{word}\t{count}\n")

        file.write(f"\nTOTAL_WORDS: {len(words)}\n")
        file.write(f"ELAPSED_SECONDS: {elapsed_time:.6f}\n")

        if errors:
            file.write("\nERRORES (lineas invalidas; se continuo el procesamiento):\n")
            for error in errors:
                file.write(error + "\n")


if __name__ == "__main__":
    main()
