import numpy as np

def create_array():
    print("Select the type of array to create:")
    print("1. 1D Array\n2. 2D Array\n3. 3D Array")
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        elements = list(map(int, input("Enter elements separated by space: ").split()))
        arr = np.array(elements)
    elif choice == 2:
        rows = int(input("Enter the number of rows: "))
        cols = int(input("Enter the number of columns: "))
        elements = list(map(int, input(f"Enter {rows * cols} elements separated by space: ").split()))
        arr = np.array(elements).reshape(rows, cols)
    elif choice == 3:
        d1 = int(input("Enter depth: "))
        d2 = int(input("Enter rows: "))
        d3 = int(input("Enter columns: "))
        elements = list(map(int, input(f"Enter {d1 * d2 * d3} elements separated by space: ").split()))
        arr = np.array(elements).reshape(d1, d2, d3)
    else:
        print("Invalid choice.")
        return None

    print("Array created successfully:")
    print(arr)
    return arr

def indexing_slicing(arr):
    print("Choose an operation:\n1. Indexing\n2. Slicing\n3. Go Back")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        r = int(input("Enter row index: "))
        c = int(input("Enter column index: "))
        print("Indexed Value:", arr[r][c])
    elif choice == 2:
        row_range = input("Enter the row range (start:end): ")
        col_range = input("Enter the column range (start:end): ")
        r_start, r_end = map(int, row_range.split(":"))
        c_start, c_end = map(int, col_range.split(":"))
        print("Sliced Array:")
        print(arr[r_start:r_end, c_start:c_end])
    else:
        return

def math_operations(arr):
    print("Choose a mathematical operation:")
    print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division")
    choice = int(input("Enter your choice: "))
    elements = list(map(int, input(f"Enter {arr.size} elements separated by space: ").split()))
    second_arr = np.array(elements).reshape(arr.shape)
    print("Original Array:")
    print(arr)
    print("Second Array:")
    print(second_arr)
    if choice == 1:
        result = arr + second_arr
    elif choice == 2:
        result = arr - second_arr
    elif choice == 3:
        result = arr * second_arr
    elif choice == 4:
        result = arr / second_arr
    else:
        print("Invalid choice.")
        return
    print("Result of Operation:")
    print(result)

def combine_split(arr):
    print("Choose an option:\n1. Combine Arrays\n2. Split Array")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        elements = list(map(int, input(f"Enter {arr.size} elements separated by space: ").split()))
        second_arr = np.array(elements).reshape(arr.shape)
        combined = np.vstack((arr, second_arr))
        print("Combined Array (Vertical Stack):")
        print(combined)
    elif choice == 2:
        axis = int(input("Enter axis to split (0 for rows, 1 for columns): "))
        parts = int(input("Enter number of splits: "))
        split_arr = np.array_split(arr, parts, axis=axis)
        print("Split Arrays:")
        for part in split_arr:
            print(part)
    else:
        print("Invalid choice.")

def search_sort_filter(arr):
    print("Choose an option:\n1. Search a value\n2. Sort the array\n3. Filter values")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        val = int(input("Enter value to search: "))
        result = np.where(arr == val)
        print("Value found at indices:", result)
    elif choice == 2:
        sorted_arr = np.sort(arr, axis=1)
        print("Sorted Array:")
        print(sorted_arr)
        print("(Sorting applied row-wise.)")
    elif choice == 3:
        threshold = int(input("Enter threshold value: "))
        filtered = arr[arr > threshold]
        print("Filtered values greater than", threshold, ":", filtered)
    else:
        print("Invalid choice.")

def aggregates_stats(arr):
    print("Choose an aggregate/statistical operation:")
    print("1. Sum\n2. Mean\n3. Median\n4. Standard Deviation\n5. Variance")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("Sum of Array:", np.sum(arr))
    elif choice == 2:
        print("Mean of Array:", np.mean(arr))
    elif choice == 3:
        print("Median of Array:", np.median(arr))
    elif choice == 4:
        print("Standard Deviation of Array:", np.std(arr))
    elif choice == 5:
        print("Variance of Array:", np.var(arr))
    else:
        print("Invalid choice.")

def main():
    print("Welcome to the NumPy Analyzer!")
    arr = None
    while True:
        print("\nChoose an option:")
        print("1. Create a Numpy Array\n2. Perform Mathematical Operations\n3. Combine or Split Arrays")
        print("4. Search, Sort, or Filter Arrays\n5. Compute Aggregates and Statistics\n6. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            arr = create_array()
            if arr is not None:
                indexing_slicing(arr)
        elif choice == 2 and arr is not None:
            math_operations(arr)
        elif choice == 3 and arr is not None:
            combine_split(arr)
        elif choice == 4 and arr is not None:
            search_sort_filter(arr)
        elif choice == 5 and arr is not None:
            aggregates_stats(arr)
        elif choice == 6:
            print("Thank you for using the NumPy Analyzer! Goodbye!")
            break
        else:
            print("Please create an array first or enter a valid choice.")

if __name__ == "__main__":
    main()