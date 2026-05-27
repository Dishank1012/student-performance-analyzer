import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Student": ["Aman", "Sara", "John", "Priya"],
    "Marks": [85, 92, 78, 88]
}

df = pd.DataFrame(data)

print(df)

plt.bar(df["Student"], df["Marks"])
plt.title("Student Marks Analysis")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()