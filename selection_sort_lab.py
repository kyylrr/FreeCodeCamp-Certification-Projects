# Lab: Selection Sort
def selection_sort(itemList):
    if len(itemList) <=1:
        return itemList
    
    for i in range(len(itemList)):
        lowestIndex = i
        for j in range(i+1, len(itemList)):
            if itemList[j] < itemList[lowestIndex]:
                lowestIndex = j
        if lowestIndex != i:
            temp = itemList[lowestIndex]
            itemList[lowestIndex] = itemList[i]
            itemList[i] = temp
    return itemList
