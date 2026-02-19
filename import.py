import numpy as np
import pandas as pd
import matplotlib.pyplot as plt



print("========== SECTION 1 : NUMPY ==========\n")


numbers = np.arange(1, 21)
print("Numbers from 1 to 20:")
print(numbers)

matrix = numbers.reshape(4, 5)
print("\nMatrix of size 4x5:")
print(matrix)

mean_value = np.mean(numbers)
median_value = np.median(numbers)
std_value = np.std(numbers)

print("\nMean of numbers:", mean_value)
print("Median of numbers:", median_value)
print("Standard Deviation:", std_value)

even_numbers = numbers[numbers % 2 == 0]
print("\nEven numbers from the array:")
print(even_numbers)

random_matrix = np.random.randint(1, 100, (5, 5))
print("\nRandom 5x5 Matrix:")
print(random_matrix)

transpose_matrix = random_matrix.T
print("\nTranspose of the Random Matrix:")
print(transpose_matrix)



print("\n\n========== SECTION 2 : PANDAS ==========\n")

data = {
    "Name": ["Anil", "Priya", "Rahul", "Divya", "Kiran"],
    "Math": [85, 70, 90, 60, 75],
    "Science": [80, 65, 95, 55, 72],
    "English": [78, 68, 88, 58, 74]
}

df = pd.DataFrame(data)

print("Student Data:")
print(df)

print("\nFirst 5 Records:")
print(df.head())

print("\nLast 5 Records:")
print(df.tail())

print("\nChecking Missing Values:")
print(df.isnull().sum())

df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)

print("\nData after adding Average column:")
print(df)

top_student = df.loc[df["Average"].idxmax()]
print("\nStudent with Highest Average Marks:")
print(top_student)

high_math_students = df[df["Math"] > 75]
print("\nStudents who scored more than 75 in Math:")
print(high_math_students)

df["Result"] = df["Average"].apply(lambda x: "Pass" if x >= 40 else "Fail")

print("\nFinal Data with Result Column:")
print(df)



print("\n\n========== SECTION 3 : MATPLOTLIB ==========\n")

plt.figure()
plt.bar(df["Name"], df["Average"])
plt.title("Average Marks of Students")
plt.xlabel("Student Name")
plt.ylabel("Average Marks")
plt.xticks(rotation=45)
plt.show()

result_count = df["Result"].value_counts()

plt.figure()
plt.pie(result_count, labels=result_count.index, autopct="%1.1f%%")
plt.title("Pass vs Fail Distribution")
plt.show()

plt.figure()
plt.plot(df["Name"], df["Math"], marker='o', label="Math")
plt.plot(df["Name"], df["Science"], marker='o', label="Science")
plt.plot(df["Name"], df["English"], marker='o', label="English")

plt.title("Subject Marks Comparison")
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.legend()
plt.xticks(rotation=45)
plt.show()

  













