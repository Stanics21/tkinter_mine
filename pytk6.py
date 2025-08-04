import tkinter as tk
from tkinter import messagebox

def get_zodiac_sign(day, month):
    """
    Determines the zodiac sign based on the given day and month.
    """
    if (month == 12 and day >= 22) or (month == 1 and day <= 19):
        return "Capricorn ♑"
    elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
        return "Aquarius ♒"
    elif (month == 2 and day >= 19) or (month == 3 and day <= 20):
        return "Pisces ♓"
    elif (month == 3 and day >= 21) or (month == 4 and day <= 19):
        return "Aries ♈"
    elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
        return "Taurus ♉"
    elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
        return "Gemini ♊"
    elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
        return "Cancer ♋"
    elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
        return "Leo ♌"
    elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
        return "Virgo ♍"
    elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
        return "Libra ♎"
    elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
        return "Scorpio ♏"
    elif (month == 11 and day >= 22) or (month == 12 and day <= 21):
        return "Sagittarius ♐"
    else:
        return "Invalid Date"

def calculate_zodiac():
    """
    Retrieves day and month from input fields, validates them,
    and displays the corresponding zodiac sign.
    """
    try:
        day = int(day_entry.get())
        month = int(month_entry.get())

        # Basic validation for day and month
        if not (1 <= day <= 31 and 1 <= month <= 12):
            messagebox.showerror("Input Error", "Please enter valid day (1-31) and month (1-12).")
            return

        # Further validation for days in specific months
        if month in [4, 6, 9, 11] and day > 30:
            messagebox.showerror("Input Error", f"Month {month} only has 30 days.")
            return
        elif month == 2:
            if day > 29: # Allowing for leap year, but not checking for it specifically
                messagebox.showerror("Input Error", "February only has up to 29 days.")
                return
            elif day == 29:
                # A more robust app would check if the year is a leap year.
                # For simplicity, we'll allow 29 for now but note the limitation.
                pass

        zodiac = get_zodiac_sign(day, month)
        result_label.config(text=f"Your Zodiac Sign: {zodiac}")

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers for day and month.")
    except Exception as e:
        messagebox.showerror("An Error Occurred", f"An unexpected error occurred: {e}")

# Set up the main application window
app = tk.Tk()
app.title("Zodiac Sign Calculator")
app.geometry("400x300")
app.resizable(False, False) # Prevent resizing for a fixed layout

# Configure styles
app.configure(bg="#F0F8FF") # AliceBlue background
app.option_add('*Font', 'Arial 12')
app.option_add('*Button.Background', '#4682B4') # SteelBlue
app.option_add('*Button.Foreground', 'white')
app.option_add('*Label.Background', '#F0F8FF')

# Create a frame for better organization and padding
main_frame = tk.Frame(app, padx=20, pady=20, bg="#F0F8FF")
main_frame.pack(expand=True)

# Day Input
day_label = tk.Label(main_frame, text="Enter Birth Day (1-31):")
day_label.pack(pady=5)
day_entry = tk.Entry(main_frame, width=20, bd=2, relief="groove")
day_entry.pack(pady=5)

# Month Input
month_label = tk.Label(main_frame, text="Enter Birth Month (1-12):")
month_label.pack(pady=5)
month_entry = tk.Entry(main_frame, width=20, bd=2, relief="groove")
month_entry.pack(pady=5)

# Calculate Button
calculate_button = tk.Button(main_frame, text="Calculate Zodiac", command=calculate_zodiac,
                             padx=10, pady=5, relief="raised", bd=3)
calculate_button.pack(pady=20)

# Result Label
result_label = tk.Label(main_frame, text="Your Zodiac Sign: ", font=("Arial", 14, "bold"), fg="#00008B") # DarkBlue
result_label.pack(pady=10)

# Start the Tkinter event loop
app.mainloop()

