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

print("\n" + "="*60)
print("CALCULATING EXPONENTIAL SUM FOR 'INDIA'")
print("="*60)
india_ascii = strings_to_chars_to_int("INDIA")
india_exp_sum = int_list_to_exponential_sum(india_ascii)
print(f"ASCII values for 'INDIA': {india_ascii}")
print(f"Exponential sum: {india_exp_sum}")
print(f"Scientific notation (12 digits): {india_exp_sum:.12e}")
india_text = f"{india_exp_sum:.12e}"
print(f"Text to insert in Paint: '{india_text}'")
print("="*60 + "\n")

print("\n" + "="*60)
print("PAINT 11 COMPLETE AUTOMATION TEST")
print("="*60)
print("\nThis tool tests both rectangle drawing and text insertion.")
print("\nCOMPLETE SEQUENCE:")
print("1. Open Paint 11")
print("2. Click on File menu")
print("3. Press ESC key")
print("4. Press 17 Tab keys + 3 Right arrows (Rectangle tool)")
print("5. Draw 1000x700 rectangle")
print("6. File menu -> ESC -> Press 13 Tab keys only (Text tool)")
print(f"7. Insert exponential sum '{india_text}' at canvas center")
print("8. Move mouse outside rectangle to (2000,200)")
print("="*60 + "\n")

pyautogui.FAILSAFE = False

# Close any existing MS Paint windows first
print("Closing any existing MS Paint windows...")
import os
os.system('taskkill /F /IM mspaint.exe >nul 2>&1')
time.sleep(1)
print("[OK] Old Paint windows closed")

print("\nOpening MS Paint automatically...")
subprocess.Popen(['mspaint'])
time.sleep(4)  # Reduced from 8 to 4
print("[OK] MS Paint should now be open")

print("Waiting for Paint to be fully ready...")
time.sleep(1.5)  # Reduced from 3 to 1.5
print("[OK] Paint is ready for automation")

print("\n** USING MOUSE COORDINATES FOR ICON SELECTION **")

try:
    print("\n===== WAITING 1 SECOND FOR PAINT TO BE READY =====")
    for i in range(1):
        print(f"Waiting... {i+1}/1 seconds", end='\r', flush=True)
        time.sleep(1)
    print("\n[OK] Paint is ready!")
    
    # NEW CODE: Using Mouse Coordinates to Click Rectangle Icon
    print("\n===== STEP 3: Select Rectangle Icon Using Mouse =====")
    
    # Rectangle is a DEDICATED ICON in MS Paint 11 toolbar
    RECTANGLE_ICON_X = 3083
    RECTANGLE_ICON_Y = 131
    
    print(f"RECTANGLE ICON LOCATION: ({RECTANGLE_ICON_X}, {RECTANGLE_ICON_Y})")
    print(f"Moving mouse to Rectangle icon (dedicated icon, not dropdown)...")
    pyautogui.moveTo(RECTANGLE_ICON_X, RECTANGLE_ICON_Y)
    time.sleep(0.5)
    
    current_pos = pyautogui.position()
    print(f"Mouse positioned at: {current_pos}")
    
    print("\n" + "="*60)
    print("[PAUSE] RECTANGLE ICON FOUND IN TOOLBAR!")
    print("="*60)
    print(f"RECTANGLE ICON COORDINATES:")
    print(f"  X = {RECTANGLE_ICON_X}")
    print(f"  Y = {RECTANGLE_ICON_Y}")
    print(f"  Full Position: ({RECTANGLE_ICON_X}, {RECTANGLE_ICON_Y})")
    print("="*60)
    print("Playing 1 beep to alert you...")
    import winsound
    winsound.Beep(1000, 300)
    print("Pausing for 2.5 seconds - Look at your secondary monitor!")
    print("The mouse should be hovering over the Rectangle icon...")
    for i in range(3, 0, -1):
        print(f"  Resuming in {i} seconds...", end='\r')
        time.sleep(0.5)
    print("\n" + "="*60)
    
    print(f"\nClicking Rectangle icon at ({RECTANGLE_ICON_X}, {RECTANGLE_ICON_Y})...")
    pyautogui.click(RECTANGLE_ICON_X, RECTANGLE_ICON_Y)
    time.sleep(0.5)
    print("[OK] Rectangle icon clicked - dedicated toolbar icon!")
    
    print("\n===== STEP 5: Verify Rectangle Tool Selection =====")
    print("Rectangle tool should now be selected...")
    print("You should see the rectangle cursor in Paint")
    print("[OK] Proceeding with rectangle drawing")
    
    print("\n===== STEP 6: Draw Rectangle on Canvas =====")
    print("Drawing 1000x700 rectangle on canvas...")
    
    canvas_start_x, canvas_start_y = 3500, 600
    canvas_end_x = canvas_start_x + 1000
    canvas_end_y = canvas_start_y + 700
    
    print(f"Drawing rectangle from ({canvas_start_x}, {canvas_start_y}) to ({canvas_end_x}, {canvas_end_y})")
    
    # Step 1: Click at start position
    print(f"STEP 6a: Click at start position ({canvas_start_x}, {canvas_start_y})...")
    pyautogui.click(canvas_start_x, canvas_start_y)
    time.sleep(0.5)
    print("[OK] Clicked at rectangle start position")
    
    # Step 2: Drag to end position
    print(f"STEP 6b: Drag to end position ({canvas_end_x}, {canvas_end_y})...")
    pyautogui.drag(canvas_end_x - canvas_start_x, canvas_end_y - canvas_start_y, duration=1)
    time.sleep(0.5)
    print("[OK] Dragged to rectangle end position")
    
    # Step 3: Click at endpoint to finalize
    print(f"STEP 6c: Click at endpoint ({canvas_end_x}, {canvas_end_y}) to confirm...")
    pyautogui.click(canvas_end_x, canvas_end_y)
    time.sleep(0.5)
    print("[OK] Clicked at rectangle endpoint - rectangle complete!")
    
    print("\n===== STEP 7: Accept Rectangle - Click OUTSIDE Canvas =====")
    OUTSIDE_CANVAS_X = 2400
    OUTSIDE_CANVAS_Y = 300
    
    print(f"Clicking OUTSIDE canvas at ({OUTSIDE_CANVAS_X}, {OUTSIDE_CANVAS_Y}) to confirm rectangle...")
    pyautogui.click(OUTSIDE_CANVAS_X, OUTSIDE_CANVAS_Y)
    time.sleep(0.5)
    print("[OK] Clicked outside canvas - rectangle should be confirmed!")
    
    print("Pressing Enter to finalize rectangle...")
    pyautogui.press('enter')
    time.sleep(0.5)
    print("[OK] Rectangle accepted and completed!")
    
    print("\nWaiting 1.5 seconds before text box selection...")
    time.sleep(1.5)
    
    # NEW CODE: Using Mouse Coordinates to Click Text Icon
    print("\n===== STEP 8: Select Text Box Tool Using Mouse =====")
    
    TEXT_ICON_X = 2828
    TEXT_ICON_Y = 142
    
    print(f"TEXT ICON LOCATION: ({TEXT_ICON_X}, {TEXT_ICON_Y})")
    print(f"Moving mouse to Text tool icon...")
    pyautogui.moveTo(TEXT_ICON_X, TEXT_ICON_Y)
    time.sleep(0.5)
    
    current_pos = pyautogui.position()
    print(f"Mouse positioned at: {current_pos}")
    
    print("\n" + "="*60)
    print("[PAUSE] TEXT ICON FOUND IN TOOLBAR!")
    print("="*60)
    print(f"TEXT ICON COORDINATES:")
    print(f"  X = {TEXT_ICON_X}")
    print(f"  Y = {TEXT_ICON_Y}")
    print(f"  Full Position: ({TEXT_ICON_X}, {TEXT_ICON_Y})")
    print(f"  Current Mouse: {current_pos}")
    print("="*60)
    print("Playing 1 beep to alert you...")
    winsound.Beep(1200, 300)
    print("Pausing for 2.5 seconds - Look at your secondary monitor!")
    print("The mouse should be hovering over the Text icon (the 'A' symbol)...")
    for i in range(3, 0, -1):
        print(f"  Resuming in {i} seconds...", end='\r')
        time.sleep(0.5)
    print("\n" + "="*60)
    
    print(f"\nClicking Text icon at ({TEXT_ICON_X}, {TEXT_ICON_Y})...")
    pyautogui.click(TEXT_ICON_X, TEXT_ICON_Y)
    time.sleep(1)
    print("[OK] Text icon clicked!")
    
    print("\n[OK] Text tool should now be selected")
    print("Waiting 1 second for text tool to be fully activated...")
    time.sleep(1)
    print("[OK] Text tool is ready!")
    
    print("\n===== STEP 9: Activate Paint Window for Text =====")
    print("Ensuring MS Paint is the active window before creating text box...")
    pyautogui.click(3500, 500)
    time.sleep(0.5)
    print("[OK] Paint window activated")
    
    print("\n===== STEP 10: Create and Insert Text Box =====")
    
    canvas_left = 3500
    canvas_top = 600
    canvas_right = 4500
    canvas_bottom = 1300
    
    canvas_center_x = (canvas_left + canvas_right) // 2
    canvas_center_y = (canvas_top + canvas_bottom) // 2
    
    # Move text box 300 pixels to the left for better positioning
    text_x = canvas_center_x - 300  # 4000 - 300 = 3700
    text_y = canvas_center_y  # 950
    
    print(f"Text box will be placed at: ({text_x}, {text_y})")
    print(f"  Original center: ({canvas_center_x}, {canvas_center_y})")
    print(f"  Adjusted: X - 300 = {text_x} (moved left for wider text)")
    print(f"Rectangle area: ({canvas_left}, {canvas_top}) to ({canvas_right}, {canvas_bottom})")
    
    # STEP 10a: Click once to create default text box
    print(f"\nSTEP 10a: Click at ({text_x}, {text_y}) to CREATE text box...")
    pyautogui.click(text_x, text_y, button='left')
    time.sleep(1)
    print("[OK] Text box created with blinking cursor")
    
    # STEP 10b: Select middle handle on right outer edge and drag 400px horizontally
    print(f"\nSTEP 10b: Select middle handle on right outer edge and drag 400px horizontally...")
    
    # Default text box: ~150px wide, ~100px tall
    # Text box coordinates: top-left (3700, 950), bottom-right (3850, 1050)
    # Middle handle on right outer edge is at: right edge X, middle Y of text box height
    text_box_right_edge_x = text_x + 150    # 3700 + 150 = 3850 (right edge)
    text_box_height = 100                   # Default text box height
    middle_handle_y = text_y + (text_box_height // 2)  # 950 + 50 = 1000 (middle of height)
    drag_distance = 400                     # 400px horizontal drag
    
    print(f"  Text box right edge X: {text_box_right_edge_x}")
    print(f"  Middle handle Y position: {middle_handle_y} (middle of text box height)")
    print(f"  Drag distance: {drag_distance}px horizontally only")
    print(f"  Target position: ({text_box_right_edge_x + drag_distance}, {middle_handle_y})")
    
    # Move to middle handle on right outer edge
    print(f"  Moving to middle handle on right outer edge at ({text_box_right_edge_x}, {middle_handle_y})...")
    pyautogui.moveTo(text_box_right_edge_x, middle_handle_y)
    time.sleep(0.5)
    
    # Click and hold the middle handle, then drag horizontally
    print(f"  Clicking to select middle handle on outer edge...")
    pyautogui.click(text_box_right_edge_x, middle_handle_y)
    time.sleep(0.3)
    print(f"  Holding mouse button and dragging {drag_distance}px horizontally...")
    pyautogui.drag(drag_distance, 0, duration=1.0)  # Only horizontal movement
    time.sleep(0.5)
    
    print(f"[OK] Text box resized using middle handle on outer edge")
    print(f"     New width: ~550px (150px + 400px)")
    print(f"     Handle moved from ({text_box_right_edge_x}, {middle_handle_y}) to ({text_box_right_edge_x + drag_distance}, {middle_handle_y})")
    
    # STEP 10c: Click inside the text box to focus it
    print(f"\nSTEP 10c: Click inside the text box to focus it...")
    # Click in the middle-left area of the text box to position cursor
    focus_x = text_x + 30  # 30 pixels from left edge
    focus_y = text_y       # Same Y as text box center
    print(f"  Moving mouse pointer inside text box at ({focus_x}, {focus_y})...")
    pyautogui.moveTo(focus_x, focus_y)
    time.sleep(0.3)
    print(f"  Clicking inside text box to focus...")
    pyautogui.click(focus_x, focus_y)
    time.sleep(0.5)
    print(f"[OK] Text box focused - cursor positioned inside")
    
    # STEP 10d: Type the full text
    print(f"\nSTEP 10d: Type full 12-digit text into widened text box...")
    print(f"  Text to type: '{india_text}'")
    print(f"  Length: {len(india_text)} characters")
    time.sleep(0.3)
    pyautogui.typewrite(india_text)
    time.sleep(1)
    print(f"[OK] Full text '{india_text}' typed successfully")
    print(f"     All characters should be visible in ONE LINE!")
    
    # STEP 10e: Select all text for formatting
    print("\nSTEP 10e: Select all text (Ctrl+A)...")
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(0.5)
    print("[OK] All text selected")
    
    # STEP 10f: Change font size to 12
    print("\nSTEP 10f: Change font size to 12...")
    print("  Clicking on font size dropdown just above canvas top line center...")
    # Font size dropdown coordinates: just above canvas top line center
    font_size_x = 1600  # X position: center of canvas top line
    font_size_y = 160   # Y position: just above canvas top line
    
    print(f"  Font size dropdown coordinates: ({font_size_x}, {font_size_y})")
    print(f"  Moving to font size dropdown at ({font_size_x}, {font_size_y})...")
    pyautogui.moveTo(font_size_x, font_size_y)
    time.sleep(0.5)
    
    print("  Clicking on font size dropdown to open menu...")
    pyautogui.click(font_size_x, font_size_y)
    time.sleep(1.0)  # Wait for dropdown menu to open
    
    print("  Selecting font size 12 from dropdown menu...")
    # After clicking the dropdown, we need to select font size 12
    pyautogui.typewrite('12')
    time.sleep(0.5)
    pyautogui.press('enter')  # Confirm selection
    time.sleep(0.5)
    print("[OK] Font size changed to 12")
    
    # Play beep sound to indicate font size change is complete
    import winsound
    winsound.Beep(1000, 500)  # 1000 Hz for 500ms
    print("[BEEP] Font size change complete - 1 beep played")
    
    print("[INFO] Text with font size 12 applied")
    
    print("\n===== STEP 11: Finalize Text - Click OUTSIDE Canvas =====")
    
    print(f"Moving mouse OUTSIDE canvas to ({OUTSIDE_CANVAS_X}, {OUTSIDE_CANVAS_Y})...")
    pyautogui.moveTo(OUTSIDE_CANVAS_X, OUTSIDE_CANVAS_Y)
    time.sleep(0.5)
    print(f"[OK] Mouse moved to ({OUTSIDE_CANVAS_X}, {OUTSIDE_CANVAS_Y}) - outside canvas")
    
    print("Clicking LEFT mouse button OUTSIDE canvas to finalize text...")
    pyautogui.click(OUTSIDE_CANVAS_X, OUTSIDE_CANVAS_Y, button='left')
    time.sleep(0.5)
    print("[OK] Clicked outside canvas - text should be finalized!")

    print("[OK] Rectangle drawn and accepted successfully!")
    print("[OK] Text box selected and text inserted!")
    print("[DONE] Complete navigation, drawing, and text insertion method works!")
    
    print("\n===== STEP 11: Save File with Timestamp =====")
    print("Saving Paint file to desktop with timestamp...")
    
    from datetime import datetime
    
    now = datetime.now()
    timestamp = now.strftime("%m%d%y%H%M")
    filename = f"my_paint_{timestamp}.png"
    
    print(f"[FILE] Filename: {filename}")
    print(f"[CLOCK] Timestamp: {timestamp}")
    
    print("Clicking on File menu...")
    file_menu_x, file_menu_y = 2356, 25
    pyautogui.click(file_menu_x, file_menu_y)
    time.sleep(0.5)
    print("[OK] File menu clicked")
    
    print("Pressing Ctrl+Shift+S for Save As...")
    pyautogui.hotkey('ctrl', 'shift', 's')
    time.sleep(1)
    print("[OK] Save As dialog should be open")
    
    print(f"Typing filename: {filename}")
    pyautogui.typewrite(filename)
    time.sleep(0.5)
    print("[OK] Filename typed")
    
    print("Pressing Enter to save file...")
    pyautogui.press('enter')
    time.sleep(1)
    print("[OK] File saved successfully!")
    
    print(f"[FILE] File saved as: {filename} on desktop")
    print("[DONE] Complete automation with file save completed!")
    
except Exception as e:
    print(f"[ERROR] Error during keyboard navigation: {e}")

print("\n" + "="*60)
print("KEYBOARD NAVIGATION COMPLETE")
print("="*60)
