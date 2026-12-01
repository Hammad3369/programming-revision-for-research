# Error occur when python cannot perform what we asked 

number = 10
print(number /0) # Zero division error

numbers = [10, 20, 30]
print(numbers[5]) # list index error

age = int("hello")
print(age) # value error

# try:
#     number = int("25")
#     print(number)

try:
    number = int("hello")

except:
    print("something went wrong")

try: 
    number = int("hello")

except ValueError:
    print("that was not a valid number")

print(int("hello"))

add = "10" + 5 #type error
print(add)

dna = "Atgc"
print(dna[10]) # String out of index

samples = {
    "S01": 2.5
}                     #type error
print(samples("S05"))

try:
    number = (int(input("Enter a number: ")))
    print(number * 2)

except ValueError:
    print("please enter a valid nyumber")

#Multiple except

try:
    number = int(input("Number: "))
    result = 100 / number

except ValueError:
    print("You didn't enter the number.")

except ZeroDivisionError:
    print("You can't divide by zero")

# We can use else when the try block succeeds

try:
    number = int("25")

except ValueError:
    print("invalid number")

else:
    print("conversion successful")


# Finally means; Run this no matter what, purpose of using "finally" to cleanup the resources
try:
    number = int("25")

except ValueError:
    print("Invalid")

finally:
    print("Finished")

# Sometimes, we create our own errors instead of handling.
protein_conc = -5

if protein_conc < 0:
    raise ValueError("Protein Concentration cannot be negative")

# FILE I/O, I = Input, and O = Output, we can read from the file and also write to the file
# Actually what we do, is open the file, read and write to it, and after we closed it.

# First way
file = open("data.txt", "r") # 'r' means read
content = file.read()
print(content)
file.close()

# But the most preferred way is 
with open("data.txt", "r") as file:

    content = file.read()

print(content)

# what happens actually while using 'with', we open the file, use it, leave block, and the block.

# read(), we can read entire file as one string.

with open("data.txt", "r") as file:
    line = file.readline() # Here I read one line


with open("data.txt", "r") as file:
    lines = file.readlines() # Here I read all lines
print(lines)

# we have a best practice to process large files one by one 

with open("data.txt", "r") as file:
    for line in file:
        line = line.strip()
        print(line)

# Writting Files, "w":

with open("output.txt", "w") as file:
    file.write("Hello Pyhton")

with open("output.txt", "w") as file:
    file.write("NEW DATA")

# In python we use "a", used to append data
with open("output.txt", "a") as file:
    file.write("\nMore data")

import csv
with open("samples.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# In case, we have column with names

import csv
with open('samples.csv', "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row)

from math import sqrt
print(sqrt(25))

import pandas as pd
df = pd.read_csv("samples.csv")
print(df) # we can see the data frame

# if we want to see one column
print(df["protein_conc"])
print(df["protein_conc"].mean()) # we can calculate the mean
print(df["protein_conc"].std())

# There are two ways to calculate standard deviation, one is plain python, and use math version
import csv
import math
concentrations = []
with open("samples.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        concentration = float(row["protein_conc"])
        concentrations.append(concentration)

mean = sum(concentrations) / len(concentrations)

squared_differences = []
for value in concentrations:
    difference = value - mean
    squared = difference ** 2
    squared_differences.append(squared)

sample_variance = sum(squared_differences) / (len(concentrations) - 1)
sample_std = math.sqrt(sample_variance)

print(f"Mean: {mean}")
print(f"Standard deviation: {sample_std}")

# Second version is with usage of pandas
import pandas as pd 
df = pd.read_csv("samples.csv")
mean = df["protein_conc"].mean()
std = df["protein_conc"].std()

print(f"Mean: {mean}")
print(f"Standard deviation: {std}")

# In case, we have a some errors in data 
import csv
concentrations = []
with open('samples_1.csv', "r") as file:
    reader = csv.DictReader(file)
    for row in reader:

     try:
        concentration = float(row["protein_conc"])
        concentrations.append(concentration)

     except ValueError:
         print(f"Invalid value for {row['sample_id']}")

import csv
def read_concentrations(filename):
    concentrations = []
    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                concentration = float(row['protein_conc'])
                concentrations.append(concentration)
            except ValueError:
                print(f"skipping{row['sample_id']}")

    return concentrations
values = read_concentrations("samples.csv")
print(values)
