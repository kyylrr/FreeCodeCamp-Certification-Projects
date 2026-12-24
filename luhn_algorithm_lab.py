# Lab: Luhn Algorithm
def verify_card_number (stringDig):
    cleaned = stringDig.replace(" ", "").replace("-", "")

    numericalList = [int(cleaned[-1])]
    for i in range (len(cleaned)-2, -1, -1):
        digit = int(cleaned[i])
        if (len(cleaned) - 1 - i) % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        numericalList.append(digit)    
    total = sum(numericalList)

    if total%10 != 0:
        return 'INVALID!'
    else:
        return 'VALID!'
