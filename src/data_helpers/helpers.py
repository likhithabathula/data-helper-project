
def clean_text(text: str) -> str:
    """Remove extra spaces and convert text to lowercase."""
    return " ".join(text.strip().lower().split())


def remove_duplicates(data: list) -> list:
    """Remove duplicate items while preserving their order."""
    return list(dict.fromkeys(data))


def calculate_average(numbers: list[float]) -> float:
    """Calculate the average of a list of numbers."""
    if not numbers:
        raise ValueError("Cannot calculate average of an empty list.")

    return sum(numbers) / len(numbers)
