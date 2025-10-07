#Implementation of Boyer-Moore Algorithm in Python
def bad_character_table(pattern):
    """Preprocess the pattern to create a bad character table."""
    table = {}
    for i, char in enumerate(pattern):
        table[char] = i
    return table


def boyer_moore_search(text, pattern):
    """Search for all occurrences of pattern in text using Boyer–Moore (bad character rule)."""
    n, m = len(text), len(pattern)
    if m == 0:
        return []

    bad_char = bad_character_table(pattern)
    result = []
    shift = 0

    while shift <= n - m:
        j = m - 1

        # Match from right to left
        while j >= 0 and pattern[j] == text[shift + j]:
            j -= 1

        if j < 0:
            # Match found
            result.append(shift)
            shift += (m - bad_char.get(text[shift + m], -1)) if shift + m < n else 1
        else:
            # Use bad character rule to decide shift
            shift += max(1, j - bad_char.get(text[shift + j], -1))

    return result


# Example usage
text = "ABAAABCDABCDA"
pattern = "ABCDA"
print(boyer_moore_search(text, pattern))
