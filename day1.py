from math import floor

with open("day1input.txt", "r") as inputFile:
    lines = [line.strip() for line in inputFile]


position = 50
password = 0


def shiftPosition(localPosition, shiftString):

    global position
    global password

    direction = shiftString[0]

    shift = shiftString[1:]
    numericalShift = float(shift)

    if direction == "L":
        localPosition -= numericalShift
        if localPosition < 0:

            rotationsFloat = localPosition / 100
            rotations = abs(floor(rotationsFloat))

            password += rotations

            localPosition = (100 + localPosition) % 100

    elif direction == "R":
        localPosition += numericalShift
        if localPosition >= 100:

            rotationsFloat = localPosition / 100
            rotations = abs(floor(rotationsFloat))

            password += rotations

            localPosition = (localPosition - 100) % 100

    position = localPosition

    # if position == 0:
    #   password += 1


for line in lines:
    shiftPosition(position, line)

print(password)
