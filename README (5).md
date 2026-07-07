# NumPy Analyzer

A simple interactive command-line tool built with **Python** and **NumPy** that lets you create, manipulate, and analyze arrays through a menu-driven interface — no coding required to use it.

## Features

- **Create a NumPy Array** — Build 1D, 2D, or 3D arrays by entering elements manually.
- **Perform Mathematical Operations** — Add, subtract, multiply, or divide two arrays of the same shape.
- **Combine or Split Arrays** — Stack arrays vertically or split an array into sections.
- **Search, Sort, or Filter Arrays** — Find a value's index, sort rows, or filter values above a threshold.
- **Compute Aggregates and Statistics** — Calculate sum, mean, median, standard deviation, and variance.

## How to Run

```bash
python PRO_8.py
```

Then follow the on-screen menu prompts.

## Menu Overview

```
Welcome to the NumPy Analyzer!
==================================================
Choose an option:
1. Create a Numpy Array
2. Perform Mathematical Operations
3. Combine or Split Arrays
4. Search, Sort, or Filter Arrays
5. Compute Aggregates and Statistics
6. Exit
```

## Example Walkthrough

### 1. Creating a 2D Array

Choose option **1**, then select **2D Array**, enter the number of rows/columns, and provide the elements.

![Creating a 2D array](images/71.png)

### 2. Indexing / Slicing the Array

After creation, you can slice the array by specifying row and column ranges.

![Sliced array output](images/72.png)

### 3. Performing Mathematical Operations

Choose option **2** to perform element-wise addition, subtraction, multiplication, or division with a second array of the same shape.

![Addition of two arrays](images/73.png)

## Requirements

- Python 3.x
- NumPy (`pip install numpy`)

## Project Files

- `PRO_8.py` — Main program source code
- `images/` — Screenshots demonstrating program usage
