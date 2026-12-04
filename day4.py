from pathlib import Path

DATA_FILE = Path(__file__).parent / "day4.txt"
WILDCARD = "?"

def read_barcodes(path):
    return path.read_text(encoding="utf-8").strip().splitlines()

def shortest_pattern(barcode):
    for length in range(1, len(barcode)):
        pattern = find_pattern_of_length(length, barcode)
        if pattern is not None:
            return pattern

    return barcode

def find_pattern_of_length(length, barcode):
    pattern = [WILDCARD] * length

    for index, character in enumerate(barcode):
        if character == WILDCARD:
            continue

        slot = index % length
        slot_has_another_letter = pattern[slot] not in (WILDCARD, character)
        if slot_has_another_letter:
            return None

        pattern[slot] = character

    return "".join(pattern)

def count_instructions(barcode):
    return len(shortest_pattern(barcode))

def main():
    barcodes = read_barcodes(DATA_FILE)
    print(sum(count_instructions(barcode) for barcode in barcodes))

    joined_barcode = "".join(barcodes)
    print(count_instructions(joined_barcode))

if __name__ == "__main__":
    main()
