import numpy as np

# creating an array
arr = np.array([1, 2, 3, 4, 5])
print(arr)

#performing mathematical operations
print(np.mean(arr))  #mean
print(np.sum(arr))   #sum

#performing basic operations
arr_squared = arr ** 2  #squaring
arr_sum = np.sum(arr)   #sum of elements
arr_mean = np.mean(arr)  #mean of elements


#reshaping array
reshaped_arr = arr.reshape(5,1)    #reshaping to a column vector


print("Original array :", arr)
print("Squared array :", arr_squared)
print("Sum :", arr_sum)
print("Mean :", arr_mean)
print("Reshaped array :", reshaped_arr)

arr = np.array([
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10]
])
print(arr.size)

