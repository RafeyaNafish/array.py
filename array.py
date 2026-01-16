n=int(input("Enter no of element:"))
arr = []
for i in range(n):
    element = int(input(f"Enter element {i+1}:"))
    arr.append(element)
print("Element of the array are:")
for i in range(n):
    print(arr[i], end=" ")