import tkinter as tk
from tkinter import ttk
from predict import predict_survival

def get_prediction():
    result, prob = predict_survival(
        int(pclass.get()),
        sex.get(),
        int(age.get()),
        int(sibsp.get()),
        int(parch.get()),
        float(fare.get()),
        embarked.get()
    )

    # Convert result
    result_text = "Survived" if result == 1 else "Not Survived"

    # Show on GUI
    output_label.config(
        text=f"{result_text}\nChance: {round(prob*100, 2)}%")
# Window
root = tk.Tk()
root.title("Titanic Survival Predictor")
root.geometry("550x700")

# Pclass
tk.Label(root, text="Passenger Class").pack()
pclass = ttk.Combobox(root, values=[1,2,3])
pclass.pack()

# Sex
tk.Label(root, text="Sex").pack()
sex = ttk.Combobox(root, values=["male","female"])
sex.pack()

# Age
tk.Label(root, text="Age").pack()
age = tk.Entry(root)
age.pack()

# SibSp
tk.Label(root, text="Siblings/Spouses").pack()
sibsp = tk.Entry(root)
sibsp.pack()

# Parch
tk.Label(root, text="Parents/Children").pack()
parch = tk.Entry(root)
parch.pack()

# Fare
tk.Label(root, text="Fare").pack()
fare = tk.Entry(root)
fare.pack()

# Embarked
tk.Label(root, text="Embarked").pack()
embarked = ttk.Combobox(root, values=["S","C","Q"])
embarked.pack()

# Button
tk.Button(root, text="Predict", command=get_prediction).pack(pady=10)

# Output
output_label = tk.Label(root, text="", font=("Arial", 24))
output_label.pack()

root.mainloop()