import numpy as np

arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])

# 1. Element in third row, first column
print("1.", arr[2, 0])

# 2. Second column
print("2.", arr[:, 1])

# 3. Data type of array elements
print("3.", arr.dtype)

# 4. Copy and modify first element
arr_copy = arr.copy()
arr_copy[0, 0] = 999
print("4. Original array after copy modification:", arr[0, 0])  # unaffected

# 5. View and modify first element
arr_view = arr.view()
arr_view[0, 0] = 555
print("5. Original array after view modification:", arr[0, 0])  # affected

# 6. Shape of array
print("6.", arr.shape)

# 7. Loop to print elements with position
print("7.")
for i in range(arr.shape[0]):
    for j in range(arr.shape[1]):
        print(f"Element at ({i},{j}) = {arr[i,j]}")

# 8. Join with new array
new_arr = np.array([[1,2,3],[4,5,6],[7,8,9]])
print("8. Vertical stack:\n", np.vstack((arr, new_arr)))
print("8. Horizontal stack:\n", np.hstack((arr, new_arr)))

# 9. Split into 3 arrays by columns
split_arr = np.hsplit(arr, 3)
print("9. Split arrays:", split_arr)

# 10. Position of value 60
pos = np.where(arr == 60)
print("10. Position of 60:", list(zip(pos[0], pos[1])))

# 11. Sort each row
print("11. Sorted rows:\n", np.sort(arr, axis=1))

# 12. Filter elements > 50
filtered = arr[arr > 50]
print("12. Elements > 50:", filtered)

# 13. Random 2x3 array
rand_arr = np.random.randint(1, 101, size=(2,3))
print("13. Random array:\n", rand_arr)

# 14. Use np.add() on original array
added = np.add(arr, 10)
print("14. Array after adding 10:\n", added)