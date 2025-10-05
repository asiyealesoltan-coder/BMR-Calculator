
import tkinter as tk
from tkinter import ttk

def bmr_mifflin(weight, height, age, sex):
    if sex.lower().startswith('f'):
        return 10 * weight + 6.25 * height - 5 * age - 161
    else:
        return 10 * weight + 6.25 * height - 5 * age + 5

def calculate():
    try:
        weight = float(entry_weight.get())
        height = float(entry_height.get())
        age = int(entry_age.get())
        sex = sex_var.get()
        activity = activity_var.get()

        bmr = bmr_mifflin(weight, height, age, sex)

        factor = factors.get(activity, 1.0)
        tdee = bmr * factor

        label_result.config(
            text=f"BMR = {bmr:.1f} Calories/Day\n"
                 f"TDEE = {tdee:.1f} Calories/Day\n"
                 f"TDEE +20% = {tdee*1.2:.1f} Calories/Day"
        )
    except ValueError:
        label_result.config(text="Please enter correct values")

# ساخت پنجره
root = tk.Tk()
root.title("Calculator BMR و TDEE")


window_width = 400
window_height = 350

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)

root.geometry(f"{window_width}x{window_height}+{x}+{y}")


# متغیرها
sex_var = tk.StringVar(value="female")
activity_var = tk.StringVar(value="sedentary")

factors = {'sedentary':1.2,'light':1.375,'moderate':1.55,'very':1.725,'extra':1.9}



# ورودی‌ها
tk.Label(root, text="Weight (kg):").grid(row=0, column=0, sticky="w")
entry_weight = tk.Entry(root)
entry_weight.grid(row=0, column=1)

tk.Label(root, text="Height (cm):").grid(row=1, column=0, sticky="w")
entry_height = tk.Entry(root)
entry_height.grid(row=1, column=1)

tk.Label(root, text="Age:").grid(row=2, column=0, sticky="w")
entry_age = tk.Entry(root)
entry_age.grid(row=2, column=1)

tk.Label(root, text="Gender").grid(row=3, 

column=0, sticky="w")
ttk.Combobox(root, textvariable=sex_var, values=["female","male"]).grid(row=3, column=1)

tk.Label(root, text="Activity coefficient:").grid(row=4, column=0, sticky="w")
ttk.Combobox(root, textvariable=activity_var,
             values=list(factors.keys())).grid(row=4, column=1)

# دکمه محاسبه
tk.Button(root, text="Calculation", command=calculate).grid(row=5, columnspan=2, pady=5)

# خروجی
label_result = tk.Label(root, text="", fg="blue", justify="left")

label_result.grid(row=6, columnspan=2)

root.mainloop()