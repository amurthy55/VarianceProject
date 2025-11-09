#  VarianceCalculation/q-calculate-variance.json contains an array of 1000 measurements from the latest production run.

# What is the sample variance of these measurements?
# Calculate the sample variance (using N-1 denominator) using Python. Write the answer rounded to 2 decimal places, e.g. 123.45.
import json
import statistics
with open('/home/amurthy/Documents/TDS_ROE/VarianceCalculation/q-calculate-variance.json', 'r') as file:
    data = json.load(file)
variance = statistics.variance(data)
print(round(variance, 2))