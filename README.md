# Romeo and Juliet – Word Frequency Analyzer

A Python script that analyzes the full text of William Shakespeare's *Romeo and Juliet* and prints the top 50 most frequent words in descending order.

This was part of my Learning Journey @MSIT (Term 2)

## Features

- Splits the *PLAY* text into individual words.
- Normalizes text to lowercase and strips punctuation marks for accurate counting.
- Counts word occurrences using a frequency dictionary.
- Sorts and displays the top 50 most common words along with their counts.

## Project Structure

- `frequency.py` – Main script containing text cleaning, frequency counting, sorting, and output logic.
- `romeo_and_juliet.py` – Module providing the `PLAY` string constant.

## Usage

#### Run the script in your terminal:

```
python3 frequency.py
```
#### Example Output:
```
Top 50 most frequent words:
the: 611
I: 551
and: 475
to: 452
a: 401
of: 364
my: 304
...
```