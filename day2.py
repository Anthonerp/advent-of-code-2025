with open("day2input.txt", "r") as inputFile:
    lines = [line.split(",") for line in inputFile][0]

strippedLines = [line.strip() for line in lines]


def findHasRepeatingSequence(numberString: str):

    halfIndex = int(len(numberString) / 2)
    for divisor in range(1, halfIndex + 1):
        charSequence = numberString[:divisor]

        if numberString.count(charSequence) == (len(numberString) / len(charSequence)):
            return True

    return False


def findInvalidNumbersInList(listOfNumbers):

    invalidNumbers = []

    for num in listOfNumbers:

        hasRepeatingSequence = findHasRepeatingSequence(num)

        if hasRepeatingSequence:
            invalidNumbers.append(num)

    return invalidNumbers


def findInvalidNumbersInRange(rangeString: str):

    ranges = rangeString.split("-")
    lowerRange = int(ranges[0])
    upperRange = int(ranges[1])

    numbersInRage = []

    for num in range(lowerRange, upperRange + 1):

        numbersInRage.append(str(num))

    return findInvalidNumbersInList(numbersInRage)


def addUpInvalidNumbers(invalidNumbersMasterList):
    invalidNumberCounter = 0
    for numberList in invalidNumbersFromInputFile:
        for number in numberList:
            invalidNumberCounter += int(number)

    return invalidNumberCounter


invalidNumbersFromInputFile = []
for line in strippedLines:
    invalidNumbersFromInputFile.append(findInvalidNumbersInRange(line))

print(addUpInvalidNumbers(invalidNumbersFromInputFile))
