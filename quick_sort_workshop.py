# Workshop: Quick Sort
def quick_sort(intlist):
    if len(intlist) <= 1:
        return intlist

    pivot = intlist[0]
    lessList = []
    equalList = []
    greatList = []

    for num in intlist:
        if num < pivot:
            lessList.append(num)
        elif num > pivot:
            greatList.append(num)
        else:
            equalList.append(num)
    
    return quick_sort(lessList) + equalList + quick_sort(greatList)
