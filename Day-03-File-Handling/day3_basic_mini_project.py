import csv
concentrations = []  # here we have a csv file

with open("samples_2.csv", "r") as file:
    reader = csv.DictReader(file)    #opening the csv file
    for row in reader:
        try:
            concentration = float(row["protein_conc"]) # here we will list of concentrations
            concentrations.append(concentration)

        except ValueError:
            print(f"Invalid value for {row['sample_id']}")

# Mean
total = sum(concentrations)
n = len(concentrations)

mean = total / n
print(f"Mean: {mean:.2f}")

# Sample SD
squared_differences = []

for x in concentrations:
    difference = x - mean
    squared_difference = difference ** 2
    squared_differences.append(squared_difference)

variance = sum(squared_differences) / (n-1)
sd = variance ** 0.5

# Results
print("\nProtein Concentration Analysis")
print("--------------------------------")
print(f"Valid samples: {n}")
print(f"Mean: {mean:.2f}")
print(f"Mean: {mean:.2f}")
print(f"Sample SD: {sd:.2f}")