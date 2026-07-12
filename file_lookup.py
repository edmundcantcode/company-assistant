# Finds files in the data folder by name. Used for questions like
# "where is the onboarding checklist".

import os

DATA_DIR = "data"

# words that appear in the question but don't help find a file
IGNORE = {"where", "is", "the", "a", "an", "find", "file", "document", "doc",
          "locate", "for", "me", "please", "can", "you", "i", "need"}


def lookup(question):
    """Return a list of file paths whose name matches words in the question."""
    words = []
    for raw in question.lower().split():
        word = raw.strip(".,!?:;\"'")
        if word and word not in IGNORE:
            words.append(word)

    matches = []
    for folder, _subfolders, files in os.walk(DATA_DIR):
        for filename in files:
            name = filename.lower()
            if any(word in name for word in words):
                matches.append(os.path.join(folder, filename))
    return matches
