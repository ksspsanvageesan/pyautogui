import pyautogui
import time

# Example: Open Notepad and type "Hello, World!"
print("Opening Notepad...")
pyautogui.press('win')
time.sleep(10)  # Wait for the Start menu to open
pyautogui.click(x=100, y=100)  # Adjust coordinates as needed
time.sleep(10)  # Wait for the context menu to open
pyautogui.rightClick(x=100, y=100)  # Open context menu
time.sleep(10)  # Wait for the context menu to open
pyautogui.move(0, 50)  # Move to "Open" option
time.sleep(10)  # Wait for the "Open" option to be highlighted
pyautogui.click()  # Click to open Notepad 
pyautogui.write('notepad')