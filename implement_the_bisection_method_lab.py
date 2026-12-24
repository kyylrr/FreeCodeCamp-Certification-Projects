# Lab: Implement the Bisection Method
def square_root_bisection(number_to_find, tolerance = 1e-7, maximum = 100):
    if (number_to_find <0):
        raise ValueError("Square root of negative number is not defined in real numbers")
    elif (number_to_find == 0 or number_to_find == 1):
        print(f'The square root of {number_to_find} is {number_to_find}')
        return number_to_find
    
    low = 0
    high = max(1, number_to_find)
    res = None
    for i in range(maximum):
        mid = (low +high) /2

        if (high - low) <= tolerance:
            res = mid
            break
        elif mid**2 < number_to_find:
            low = mid
        else:
            high = mid
    
    if res is None:
        print(f"Failed to converge within {maximum} iterations")
    else:
        print(f"The square root of {number_to_find} is approximately {res}")

    return res
