with open("day3input.txt", "r") as inputFile:
    lines = [line.strip() for line in inputFile]


def findMaxJoltage(bankString: str):

    digitList = list(bankString)

    joltageString = ""

    for i in range(12):
        currentSection = digitList[: (len(digitList) - 11) + i]
        currentMaxDigit = max(currentSection)
        currentMaxDigitIndex = digitList.index(currentMaxDigit)

        joltageString += currentMaxDigit
        digitList = digitList[currentMaxDigitIndex + 1 :]

    return joltageString


joltageCounter = 0
for line in lines:
    joltageCounter += int(findMaxJoltage(line))

print(joltageCounter)
