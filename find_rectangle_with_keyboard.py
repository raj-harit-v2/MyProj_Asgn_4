import pyautogui
import time
import keyboard
import subprocess
import math

def int_list_to_exponential_sum(int_list: list) -> float:
    """Return sum of exponentials of numbers in a list (from example_mcp_server.py)"""
    return sum(math.exp(i) for i in int_list)

def strings_to_chars_to_int(string: str) -> list:
    """Return the ASCII values of the characters in a word (from example_mcp_server.py)"""
    return [int(ord(char)) for char in string]

print("CALCULATING EXPONENTIAL SUM FOR 'INDIA'")
india_ascii = strings_to_chars_to_int("INDIA")
india_exp_sum = int_list_to_exponential_sum(india_ascii)
india_text = f"{india_exp_sum:.12e}"
print(f"Text to insert: '{india_text}'")

print("PAINT 11 AUTOMATION TEST")
print("Steps: Open Paint -> Draw Rectangle -> Insert Text -> Save")

pyautogui.FAILSAFE = False

# Close any existing MS Paint windows first
import os
os.system('taskkill /F /IM mspaint.exe >nul 2>&1')
time.sleep(1)

print("Opening MS Paint...")
subprocess.Popen(['mspaint'])
time.sleep(4)
print("Paint ready")

try:
    time.sleep(1)
    
    # Select Rectangle Icon
    print("Selecting Rectangle tool...")
    RECTANGLE_ICON_X = 3083
    RECTANGLE_ICON_Y = 131
    
    pyautogui.moveTo(RECTANGLE_ICON_X, RECTANGLE_ICON_Y)
    time.sleep(0.5)
    
    import winsound
    winsound.Beep(1000, 300)
    time.sleep(2.5)
    
    pyautogui.click(RECTANGLE_ICON_X, RECTANGLE_ICON_Y)
    time.sleep(0.5)
    print("Rectangle tool selected")
    
    # Draw Rectangle
    print("Drawing rectangle...")
    canvas_start_x, canvas_start_y = 3500, 600
    canvas_end_x = canvas_start_x + 1000
    canvas_end_y = canvas_start_y + 700
    
    pyautogui.click(canvas_start_x, canvas_start_y)
    time.sleep(0.5)
    pyautogui.drag(canvas_end_x - canvas_start_x, canvas_end_y - canvas_start_y, duration=1)
    time.sleep(0.5)
    pyautogui.click(canvas_end_x, canvas_end_y)
    time.sleep(0.5)
    
    # Accept Rectangle
    OUTSIDE_CANVAS_X = 2400
    OUTSIDE_CANVAS_Y = 300
    pyautogui.click(OUTSIDE_CANVAS_X, OUTSIDE_CANVAS_Y)
    time.sleep(0.5)
    pyautogui.press('enter')
    time.sleep(0.5)
    print("Rectangle drawn")
    
    time.sleep(1.5)
    
    # Select Text Tool
    print("Selecting Text tool...")
    TEXT_ICON_X = 2828
    TEXT_ICON_Y = 142
    
    pyautogui.moveTo(TEXT_ICON_X, TEXT_ICON_Y)
    time.sleep(0.5)
    
    winsound.Beep(1200, 300)
    time.sleep(2.5)
    
    pyautogui.click(TEXT_ICON_X, TEXT_ICON_Y)
    time.sleep(1)
    print("Text tool selected")
    
    time.sleep(1)
    
    # Activate Paint Window
    pyautogui.click(3500, 500)
    time.sleep(0.5)
    
    # Create and Insert Text Box
    print("Creating text box...")
    canvas_left = 3500
    canvas_top = 600
    canvas_right = 4500
    canvas_bottom = 1300
    
    canvas_center_x = (canvas_left + canvas_right) // 2
    canvas_center_y = (canvas_top + canvas_bottom) // 2
    
    text_x = canvas_center_x - 300
    text_y = canvas_center_y
    
    # Create text box
    pyautogui.click(text_x, text_y, button='left')
    time.sleep(1)
    
    # Resize text box
    text_box_right_edge_x = text_x + 600
    text_box_height = 200
    middle_handle_y = text_y + (text_box_height // 2)
    drag_distance = 400
    
    pyautogui.moveTo(text_box_right_edge_x, middle_handle_y)
    time.sleep(0.5)
    pyautogui.click(text_box_right_edge_x, middle_handle_y)
    time.sleep(0.3)
    pyautogui.drag(drag_distance, 0, duration=1.0)
    time.sleep(0.5)
    
    # Focus text box and type
    focus_x = text_x + 30
    focus_y = text_y
    pyautogui.moveTo(focus_x, focus_y)
    time.sleep(0.3)
    pyautogui.click(focus_x, focus_y)
    time.sleep(0.5)
    
    pyautogui.typewrite(india_text)
    time.sleep(1)
    
    # Format text
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(0.5)
    
    # Change font size
    font_size_x = 1600
    font_size_y = 160
    pyautogui.moveTo(font_size_x, font_size_y)
    time.sleep(0.5)
    pyautogui.click(font_size_x, font_size_y)
    time.sleep(1.0)
    pyautogui.typewrite('12')
    time.sleep(0.5)
    pyautogui.press('enter')
    time.sleep(0.5)
    
    winsound.Beep(1000, 500)
    print("Text inserted")
    
    # Finalize Text
    pyautogui.moveTo(OUTSIDE_CANVAS_X, OUTSIDE_CANVAS_Y)
    time.sleep(0.5)
    pyautogui.click(OUTSIDE_CANVAS_X, OUTSIDE_CANVAS_Y, button='left')
    time.sleep(0.5)
    print("Text finalized")
    
    # Save File
    print("Saving file...")
    from datetime import datetime
    
    now = datetime.now()
    timestamp = now.strftime("%m%d%y%H%M")
    filename = f"my_paint_{timestamp}.png"
    
    file_menu_x, file_menu_y = 2356, 25
    pyautogui.click(file_menu_x, file_menu_y)
    time.sleep(0.5)
    pyautogui.hotkey('ctrl', 'shift', 's')
    time.sleep(1)
    pyautogui.typewrite(filename)
    time.sleep(0.5)
    pyautogui.press('enter')
    time.sleep(1)
    print(f"File saved: {filename}")
    print("Automation complete!")
    
except Exception as e:
    print(f"Error: {e}")

print("Process complete")
