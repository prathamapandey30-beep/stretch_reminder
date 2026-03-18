import tkinter as tk
from tkinter import messagebox
import time
import sys

def show_reminder(interval_seconds):
    """
    Shows a reminder popup and prints to terminal.
    Schedules the next reminder after the interval.
    """
    print(f"[{time.strftime('%H:%M:%S')}] Reminder: Time to stretch!")
    
    # Create a hidden root window for the messagebox
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    
    # Bring the popup to front
    root.attributes("-topmost", True)
    
    # Show the popup
    messagebox.showinfo("Stretch Reminder", "Time to stand up and stretch! 🧘‍♂️")
    
    # After the popup is closed, schedule the next one
    root.destroy()
    
    # Wait for the interval and repeat (in a real app, this should be non-blocking)
    # But for a simple script, we'll just loop or use recursion
    time.sleep(interval_seconds)
    show_reminder(interval_seconds)

if __name__ == "__main__":
    # Default interval: 30 minutes (1800 seconds)
    default_interval = 1800
    
    if len(sys.argv) > 1:
        try:
            interval = int(sys.argv[1])
            print(f"Starting stretch reminder with interval: {interval} seconds")
        except ValueError:
            print("Invalid interval provided. Using default 30 minutes.")
            interval = default_interval
    else:
        print("Starting stretch reminder with default 30-minute interval.")
        interval = default_interval
    
    try:
        show_reminder(interval)
    except KeyboardInterrupt:
        print("\nStretch reminder stopped.")
