# Looplist  = ["jamil", "julu", "jafar","nafisa"]

# y = 0

# while y < len(Looplist):
#  print(Looplist[y])

#  y = y + 1


#  x = 1

#  while x < 10:
#    print(x)
#    if x == 8:
#      break
#    x+= 1

#    #With the continue statement we can stop the current iteration, and continue with the next:

#  x = 1

# #  while x < 10:
# #    print(x)
# #    if x ==2:
# #      continue
# #    x+= 1


#  while x < 10:
#    print(x)
#    x+= 1

# else:
#   print("ar hoba na ba🤬🤬🤬!")

#namta banano mission🥰:

# jamil = int(input("Enter any Number🤬: "))

# x = 1

# while x <= 10:
#   print(f"{jamil} x {x} : {jamil * x} ")

#   x = x + 1 


# x = input("ar kono number aca bara😡: ")

# if x == True:
#   print (jamil)

# else:
#   print("Vagh  Bokachoda")

import tkinter as tk

# Function to generate table
def show_table():
    try:
        num = int(entry.get())
        i = 1
        result_box.delete("1.0", tk.END)  # Clear previous output

        while i <= 10:
            line = f"{num} x {i} = {num * i}\n"
            result_box.insert(tk.END, line)
            i += 1

    except ValueError:
        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END, "sala valid number De😡.")

# GUI window setup
root = tk.Tk()
root.title("Multiplication Table")
root.geometry("300x400")
root.config(bg="#B235D4")

# Input field
tk.Label(root, text="Bara tor Number DA😡🤬:", font=("Segoe UI", 12)).pack(pady=10)
entry = tk.Entry(root, font=("Segoe UI", 14), justify="center")
entry.pack(pady=5)

# Button
tk.Button(root, text="Show Table", command=show_table, bg="#6edf1d", fg="white", font=("Segoe UI", 12, "bold")).pack(pady=10)

# Result display
result_box = tk.Text(root, height=12, width=25, font=("Segoe UI", 12), bg="pink")
result_box.pack(pady=10)

root.mainloop()


  
