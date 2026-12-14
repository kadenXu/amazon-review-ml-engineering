def binary_search(target: int, candidates: list[int]):
    left = 0
    right = len(candidates) - 1
        
    while left + 1 < right:
        mid = (left + right) // 2
        current = candidates[mid]
        if current == target:
            return mid
        elif current < target:
            left = mid
        else:
            right = mid
    
    if candidates[left] == target:
        return left
    if candidates[right] == target:
        return right
    
    return None
      
             

if __name__ == '__main__':
    print("welcome to ML Engineering Class")
    print("Let's test the binary search function: ")
    lists = [1, 4, 5, 6, 19, 50, 51, 100]
    print("Given this list: ")
    print(lists)
    print("Let's find the index of 19")
    index1 = binary_search(19, lists)
    assert index1 == 4
    print(f"It's found at index {index1} (0-based)")
    
    print("Let's find the index of 20")
    index2 = binary_search(20, lists)
    assert index2 is None
    print(f"It's found at index {'Not Found' if index2 is None else index2} (0-based)")
    
    

