import numpy as np

def main():
    current_array = None
    
    while True:
        print("\nWelcome to the NumPy Analyzer!")
        print("==================================================")
        print("Choose an option:")
        print("1. Create a Numpy Array")
        print("2. Perform Mathematical Operations")
        print("3. Combine or Split Arrays")
        print("4. Search, Sort, or Filter Arrays")
        print("5. Compute Aggregates and Statistics")
        print("6. Exit")
        
        try:
            choice = input("Enter your choice: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nThank you for using the NumPy Analyzer! Goodbye!")
            break

        if choice == '1':
            print("\nArray Creation:")
            print("Select the type of array to create:")
            print("1. 1D Array")
            print("2. 2D Array")
            print("3. 3D Array")
            type_choice = input("Enter your choice: ").strip()

            if type_choice == '1':
                n = int(input("Enter the number of elements: "))
                elements = input(f"Enter {n} elements separated by space: ").split()
                current_array = np.array([float(x) if '.' in x else int(x) for x in elements])
                print("\nArray created successfully:")
                print(current_array)

            elif type_choice == '2':
                rows = int(input("Enter the number of rows: "))
                cols = int(input("Enter the number of columns: "))
                total_elements = rows * cols
                elements = input(f"Enter {total_elements} elements for the array separated by space: ").split()
                
                flat_list = [float(x) if '.' in x else int(x) for x in elements]
                current_array = np.array(flat_list).reshape(rows, cols)
                print("\nArray created successfully:")
                print(current_array)

                # Sub-menu for Indexing/Slicing
                print("\nChoose an operation:")
                print("1. Indexing")
                print("2. Slicing")
                print("3. Go Back")
                sub_choice = input("Enter your choice: ").strip()

                if sub_choice == '2':
                    row_range = input("Enter the row range (start:end): ").strip().split(':')
                    col_range = input("Enter the column range (start:end): ").strip().split(':')
                    
                    r_start, r_end = int(row_range[0]), int(row_range[1])
                    c_start, c_end = int(col_range[0]), int(col_range[1])
                    
                    sliced_arr = current_array[r_start:r_end, c_start:c_end]
                    print("\nSliced Array:")
                    print(sliced_arr)
            
            elif type_choice == '3':
                # Extension placeholder for 3D if needed
                d1 = int(input("Enter dimension 1 size: "))
                d2 = int(input("Enter dimension 2 size: "))
                d3 = int(input("Enter dimension 3 size: "))
                total = d1 * d2 * d3
                elements = input(f"Enter {total} elements: ").split()
                flat_list = [float(x) if '.' in x else int(x) for x in elements]
                current_array = np.array(flat_list).reshape(d1, d2, d3)
                print("\nArray created successfully:")
                print(current_array)

        elif choice == '2':
            print("\nMathematical Operations:")
            if current_array is None:
                print("Please create an array first (Option 1).")
                continue
            
            print("Choose a mathematical operation:")
            print("1. Addition")
            print("2. Subtraction")
            print("3. Multiplication")
            print("4. Division")
            math_choice = input("Enter your choice: ").strip()
            
            total_elements = current_array.size
            elements = input(f"\nEnter the same-size array elements ({total_elements} elements separated by space): ").split()
            flat_list = [float(x) if '.' in x else int(x) for x in elements]
            second_array = np.array(flat_list).reshape(current_array.shape)
            
            print("\nOriginal Array:")
            print(current_array)
            print("\nSecond Array:")
            print(second_array)
            
            if math_choice == '1':
                print("\nResult of Addition:")
                print(current_array + second_array)
            elif math_choice == '2':
                print("\nResult of Subtraction:")
                print(current_array - second_array)
            elif math_choice == '3':
                print("\nResult of Multiplication:")
                print(current_array * second_array)
            elif math_choice == '4':
                print("\nResult of Division:")
                print(current_array / second_array)

        elif choice == '3':
            print("\nCombine or Split Arrays:")
            if current_array is None:
                print("Please create an array first (Option 1).")
                continue
                
            print("Choose an option:")
            print("1. Combine Arrays")
            print("2. Split Array")
            comb_choice = input("Enter your choice: ").strip()
            
            if comb_choice == '1':
                total_elements = current_array.size
                elements = input(f"\nEnter the elements of another array to combine ({total_elements} elements separated by space): ").split()
                flat_list = [float(x) if '.' in x else int(x) for x in elements]
                second_array = np.array(flat_list).reshape(current_array.shape)
                
                print("\nOriginal Array:")
                print(current_array)
                print("\nSecond Array:")
                print(second_array)
                
                # Matching screenshot's Vertical Stack behavior
                combined = np.vstack((current_array, second_array))
                print("\nCombined Array (Vertical Stack):")
                print(combined)
            elif comb_choice == '2':
                # Optional implementation for split
                sections = int(input("Enter number of sections to split into: "))
                print(np.array_split(current_array, sections))

        elif choice == '4':
            print("\nSearch, Sort, and Filter:")
            if current_array is None:
                print("Please create an array first (Option 1).")
                continue
                
            print("Choose an option:")
            print("1. Search a value")
            print("2. Sort the array")
            print("3. Filter values")
            sf_choice = input("Enter your choice: ").strip()
            
            if sf_choice == '1':
                val = float(input("Enter value to search: "))
                indices = np.where(current_array == val)
                print(f"Value found at index/indices: {list(zip(indices[0], indices[1]))}")
            elif sf_choice == '2':
                print("\nOriginal Array:")
                print(current_array)
                # Matches row-wise sorting output in screenshot
                sorted_arr = np.sort(current_array, axis=-1)
                print("\nSorted Array:")
                print(sorted_arr)
                print("(Sorting applied row-wise.)")
            elif sf_choice == '3':
                cond = float(input("Filter values greater than: "))
                print("Filtered Values:", current_array[current_array > cond])

        elif choice == '5':
            print("\nAggregates and Statistics:")
            if current_array is None:
                print("Please create an array first (Option 1).")
                continue
                
            print("Choose an aggregate/statistical operation:")
            print("1. Sum")
            print("2. Mean")
            print("3. Median")
            print("4. Standard Deviation")
            print("5. Variance")
            stat_choice = input("Enter your choice: ").strip()
            
            print("\nOriginal Array:")
            print(current_array)
            
            if stat_choice == '1':
                print(f"\nSum of Array: {np.sum(current_array)}")
            elif stat_choice == '2':
                print(f"\nMean of Array: {np.mean(current_array)}")
            elif stat_choice == '3':
                print(f"\nMedian of Array: {np.median(current_array)}")
            elif stat_choice == '4':
                print(f"\nStandard Deviation: {np.std(current_array)}")
            elif stat_choice == '5':
                print(f"\nVariance: {np.var(current_array)}")

        elif choice == '6':
            print("\nThank you for using the NumPy Analyzer! Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
