from core import Lines


def rotations(lines: Lines) -> Lines:
    for line in lines:
        words = line.split()
        for index in range(len(words)):
            yield " ".join(words[index:] + words[:index])


def alphabetical(lines: Lines) -> Lines:
    return sorted(lines, key=str.casefold)
