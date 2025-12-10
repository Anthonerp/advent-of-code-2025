with open("day4input.txt", "r") as inputFile:
    lines = [line.strip() for line in inputFile]

for lineIndex in range(0, len(lines)):

    line = lines[lineIndex]

    for characterIndex in range(0, len(line)):

        if line[characterIndex == "@"]:
            lineAbove = lines[lineIndex - 1]
            lineBelow = lines[lineIndex + 1]

            rollsAbove = lineAbove[characterIndex - 1 : characterIndex + 1].count("@")
            rollsBelow = lineBelow[characterIndex - 1 : characterIndex + 1].count("@")

print(lines)
