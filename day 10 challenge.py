import random
import math
import numpy as np
import pandas as pd
import copy

def generate_data(n):
    data = []
    for i in range(n):
        student = {
            "id": i + 1,
            "marks": random.randint(40, 100),
            "attendance": random.randint(50, 100),
            "scores": [
                random.randint(10, 25),
                random.randint(10, 25)
            ]
        }
        data.append(student)
    return data


def mutate_data(data, roll_no):

    mod = roll_no % 3

    for i in range(len(data)):

        if i % 3 == mod:

            marks = data[i]["marks"]

            # math transformation
            data[i]["marks"] = marks + math.sqrt(marks)

            # modify nested list
            data[i]["scores"][0] += 5

            # modify attendance
            data[i]["attendance"] -= 5

    return data


def analyze(df):

    marks = df["marks"].to_numpy()

    mean = sum(marks) / len(marks)

    median = np.median(marks)

    std = np.std(marks)

    return mean, median, std

def calculate_drift(original_mean, modified_mean):

    drift = abs(original_mean - modified_mean)

    return drift

def classify_system(drift, threshold, copy_failure):

    if copy_failure:
        return "Copy Failure Detected"

    elif drift <= 2:
        return "Stable Data"

    elif drift <= threshold:
        return "Minor Drift"

    else:
        return "Critical Drift"



n = random.randint(10, 15)
data = generate_data(n)

roll_no = int(input("Enter roll number: "))


shallow_copy = data.copy()
deep_copy = copy.deepcopy(data)


df_original = pd.DataFrame(data)

orig_mean, orig_median, orig_std = analyze(df_original)


mutate_data(shallow_copy, roll_no)
mutate_data(deep_copy, roll_no)


df_shallow = pd.DataFrame(shallow_copy)
df_deep = pd.DataFrame(deep_copy)


mean_shallow, median_shallow, std_shallow = analyze(df_shallow)

mean_deep, median_deep, std_deep = analyze(df_deep)


drift_shallow = calculate_drift(orig_mean, mean_shallow)

drift_deep = calculate_drift(orig_mean, mean_deep)


df_original_after = pd.DataFrame(data)

copy_failure = not df_original_after.equals(df_original)


normalized_marks = (
        (df_deep["marks"] - df_deep["marks"].min())
        /
        (df_deep["marks"].max() - df_deep["marks"].min())
)


threshold = 5

result = classify_system(drift_shallow, threshold, copy_failure)


print("\n Original DataFrame ")
print(df_original)

print("\n Shallow Copy DataFrame ")
print(df_shallow)

print("\n Deep Copy DataFrame ")
print(df_deep)

print("\n Statistical Analysis ")

print("Original Mean:", float(orig_mean))
print("Shallow Mean:", float(mean_shallow))
print("Deep Mean:", float(mean_deep))

print("\nDrift (Shallow):", float(drift_shallow))
print("Drift (Deep):", float(drift_deep))


summary_tuple = (float(orig_mean), float(drift_shallow), float(orig_std))

print("\nTuple Output (mean, drift, std_dev):", summary_tuple)


print("\nNormalized Marks (Deep Copy):")
print(normalized_marks)


print("\n===== Final Result =====")
print(result)