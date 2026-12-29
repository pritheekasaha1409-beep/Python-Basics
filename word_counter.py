# Word Frequency Counter
import re
from collections import Counter

def file_open(file_name):
    try:
        with open(file_name, encoding = "utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return None

# Accepting a filename from user input
file = str(input("Enter the file name: "))

# Extracting the file contents
file_content = file_open(file)
if file_content is None:
    print("Error: File not found.")
else:
    file_content = file_content.lower()

    # Split the content into words and remove punctuation
    words = re.findall(r"[a-z']+", file_content)

    # Display the frequencies of first 10 words in descending order
    for word, count in Counter(words).most_common(10):
        print(f"{word}: {count}")
