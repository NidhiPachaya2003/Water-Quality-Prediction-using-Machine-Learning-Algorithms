import tkinter as tk
from tkinter import messagebox
import numpy as np
import pandas as pd

from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier

# ======================
# Load & Train Model
# ======================
df = pd.read_csv("water_potability.csv")
df.fillna(df.mean(), inplace=True)

X = df.drop("Potability", axis=1)
y = df["Potability"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = RandomForestClassifier(n_estimators=500, random_state=42)
model.fit(X_scaled, y)

# ======================
# GUI Design
# ======================
root = tk.Tk()
root.title("💧 Water Quality Predictor")
root.geometry("500x650")
root.configure(bg="#0f172a")  # dark blue bg

title = tk.Label(root, text="Water Potability Checker 💧",
                 font=("Arial", 18, "bold"),
                 bg="#0f172a", fg="#38bdf8")
title.pack(pady=10)

frame = tk.Frame(root, bg="#0f172a")
frame.pack()

labels = [
    "pH", "Hardness", "Solids", "Chloramines",
    "Sulfate", "Conductivity", "Organic Carbon",
    "Trihalomethanes", "Turbidity"
]

entries = []

for i, text in enumerate(labels):
    lbl = tk.Label(frame, text=text,
                   font=("Arial", 10, "bold"),
                   bg="#0f172a", fg="white")
    lbl.grid(row=i, column=0, padx=10, pady=5, sticky="w")

    entry = tk.Entry(frame, width=25,
                     bg="#1e293b", fg="white",
                     insertbackground="white")
    entry.grid(row=i, column=1, padx=10, pady=5)

    entries.append(entry)

# ======================
# Prediction Function
# ======================
def predict():
    try:
        values = [float(e.get()) for e in entries]
        values = np.array(values).reshape(1, -1)

        values = scaler.transform(values)
        result = model.predict(values)

        if result[0] == 1:
            messagebox.showinfo("Result", "✅ Water is SAFE to Drink")
        else:
            messagebox.showinfo("Result", "❌ Water is NOT Safe")

    except:
        messagebox.showerror("Error", "⚠️ Please enter valid numeric values!")

# ======================
# Button
# ======================
btn = tk.Button(root,
                text="Predict Water Quality",
                command=predict,
                font=("Arial", 12, "bold"),
                bg="#22c55e", fg="black",
                padx=10, pady=5)

btn.pack(pady=20)

# Footer
footer = tk.Label(root,
                  text="ML Project - Water Potability 💧",
                  font=("Arial", 9),
                  bg="#0f172a", fg="gray")
footer.pack(side="bottom", pady=10)

root.mainloop()