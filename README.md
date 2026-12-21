# Data Helper Project

## Project Overview

Data Helper Project is a Python utility package that provides simple and reusable functions for common data-processing tasks.

It helps developers clean text, remove duplicate values, and calculate averages efficiently.

## Features

- Clean text by removing unnecessary spaces and converting it to lowercase.
- Remove duplicate elements while preserving their original order.
- Calculate the average of numerical values.
- Handle empty input using proper exception handling.
- Includes automated unit tests using pytest.

## Project Structure

```text
data-helper-project/
│
├── src/
│   └── data_helpers/
│       ├── __init__.py
│       └── helpers.py
│
├── tests/
│   └── test_helpers.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Requirements

- Python 3.9 or above
- pytest

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project folder:

```bash
cd data-helper-project
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Import the helper functions:

```python
from src.data_helpers.helpers import (
    clean_text,
    remove_duplicates,
    calculate_average
)
```

### 1. Clean Text

```python
result = clean_text("  HELLO   WORLD  ")
print(result)
```

Output:

```text
hello world
```

### 2. Remove Duplicates

```python
result = remove_duplicates([1, 2, 2, 3, 1])
print(result)
```

Output:

```text
[1, 2, 3]
```

### 3. Calculate Average

```python
result = calculate_average([10, 20, 30])
print(result)
```

Output:

```text
20.0
```

## Running Tests

Run the following command:

```bash
python -m pytest -v
```

The test suite checks normal inputs, empty text, and exception handling.

## Technologies Used

- Python
- Pytest
- Git
- GitHub

## Author

Developed as a Python project to demonstrate reusable data-helper functions, unit testing, and version control practices.