import tkinter as tk
import time

# Function to update the time display
def update_time():
    current_time = time.strftime('%H:%M:%S')  # Format time as HH:MM:SS
    label.config(text=current_time)
    root.after(1000, update_time)  # Update the time every 1000 milliseconds (1 second)

# Create the main window
root = tk.Tk()
root.title("Clock")

# Create a label widget to display the time
label = tk.Label(root, font=('calibri', 40, 'bold'), background='black', foreground='white')
label.pack(anchor='center')

# Call the update_time function to initialize the time display
update_time()

# Run the Tkinter event loop
root.mainloop()
