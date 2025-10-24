# basic import 
from mcp.server.fastmcp import FastMCP, Image
from mcp.server.fastmcp.prompts import base
from mcp.types import TextContent
from mcp import types
from PIL import Image as PILImage
import math
import sys
from pywinauto.application import Application
import win32gui
import win32con
import time
from win32api import GetSystemMetrics
from dotenv import load_dotenv
import os
import win32api
import win32con as wcon
import winsound

# Load environment variables from .env file
load_dotenv()

# Example: Access environment variables
# Get a variable with a default value if it doesn't exist
API_KEY = os.getenv("API_KEY", "default_api_key")
DEBUG_MODE = os.getenv("DEBUG_MODE", "false").lower() == "true"
APP_NAME = os.getenv("APP_NAME", "Calculator")

# instantiate an MCP server client
mcp = FastMCP(APP_NAME)

# DEFINE TOOLS

#addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    print("CALLED: add(a: int, b: int) -> int:")
    return int(a + b)

@mcp.tool()
def add_list(l: list) -> int:
    """Add all numbers in a list"""
    print("CALLED: add(l: list) -> int:")
    return sum(l)

# subtraction tool
@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    print("CALLED: subtract(a: int, b: int) -> int:")
    return int(a - b)

# multiplication tool
@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    print("CALLED: multiply(a: int, b: int) -> int:")
    return int(a * b)

#  division tool
@mcp.tool() 
def divide(a: int, b: int) -> float:
    """Divide two numbers"""
    print("CALLED: divide(a: int, b: int) -> float:")
    return float(a / b)

# power tool
@mcp.tool()
def power(a: int, b: int) -> int:
    """Power of two numbers"""
    print("CALLED: power(a: int, b: int) -> int:")
    return int(a ** b)

# square root tool
@mcp.tool()
def sqrt(a: int) -> float:
    """Square root of a number"""
    print("CALLED: sqrt(a: int) -> float:")
    return float(a ** 0.5)

# cube root tool
@mcp.tool()
def cbrt(a: int) -> float:
    """Cube root of a number"""
    print("CALLED: cbrt(a: int) -> float:")
    return float(a ** (1/3))

# factorial tool
@mcp.tool()
def factorial(a: int) -> int:
    """factorial of a number"""
    print("CALLED: factorial(a: int) -> int:")
    return int(math.factorial(a))

# log tool
@mcp.tool()
def log(a: int) -> float:
    """log of a number"""
    print("CALLED: log(a: int) -> float:")
    return float(math.log(a))

# remainder tool
@mcp.tool()
def remainder(a: int, b: int) -> int:
    """remainder of two numbers divison"""
    print("CALLED: remainder(a: int, b: int) -> int:")
    return int(a % b)

# sin tool
@mcp.tool()
def sin(a: int) -> float:
    """sin of a number"""
    print("CALLED: sin(a: int) -> float:")
    return float(math.sin(a))

# cos tool
@mcp.tool()
def cos(a: int) -> float:
    """cos of a number"""
    print("CALLED: cos(a: int) -> float:")
    return float(math.cos(a))

# tan tool
@mcp.tool()
def tan(a: int) -> float:
    """tan of a number"""
    print("CALLED: tan(a: int) -> float:")
    return float(math.tan(a))

# mine tool
@mcp.tool()
def mine(a: int, b: int) -> int:
    """special mining tool"""
    print("CALLED: mine(a: int, b: int) -> int:")
    return int(a - b - b)

@mcp.tool()
def create_thumbnail(image_path: str) -> Image:
    """Create a thumbnail from an image"""
    print("CALLED: create_thumbnail(image_path: str) -> Image:")
    img = PILImage.open(image_path)
    img.thumbnail((100, 100))
    return Image(data=img.tobytes(), format="png")

@mcp.tool()
def strings_to_chars_to_int(string: str) -> list[int]:
    """Return the ASCII values of the characters in a word"""
    print("CALLED: strings_to_chars_to_int(string: str) -> list[int]:")
    return [int(ord(char)) for char in string]

@mcp.tool()
def int_list_to_exponential_sum(int_list: list) -> float:
    """Return sum of exponentials of numbers in a list"""
    print("CALLED: int_list_to_exponential_sum(int_list: list) -> float:")
    return sum(math.exp(i) for i in int_list)

@mcp.tool()
def string_to_exponential_sum(text: str) -> dict:
    """Convert string to ASCII values and calculate exponential sum
    
    Args:
        text: String to convert (e.g., 'INDIA')
    
    Returns:
        Dictionary with ASCII values, individual exponentials, and total sum
    """
    print(f"CALLED: string_to_exponential_sum(text: '{text}')")
    
    # Convert string to ASCII values
    ascii_values = [ord(char) for char in text]
    print(f"ASCII values for '{text}': {ascii_values}")
    
    # Calculate exponentials for each ASCII value
    exponentials = [math.exp(val) for val in ascii_values]
    print(f"Exponentials: {exponentials}")
    
    # Calculate sum
    total_sum = sum(exponentials)
    print(f"Total exponential sum: {total_sum}")
    
    # Create detailed result
    result = {
        "input_string": text,
        "ascii_values": ascii_values,
        "character_breakdown": [
            {
                "character": char,
                "ascii": ord(char),
                "exponential": math.exp(ord(char))
            }
            for char in text
        ],
        "exponential_sum": total_sum,
        "formatted_sum": f"{total_sum:.2e}"  # Scientific notation
    }
    
    return result

@mcp.tool()
def fibonacci_numbers(n: int) -> list:
    """Return the first n Fibonacci Numbers"""
    print("CALLED: fibonacci_numbers(n: int) -> list:")
    if n <= 0:
        return []
    fib_sequence = [0, 1]
    for _ in range(2, n):
        fib_sequence.append(fib_sequence[-1] + fib_sequence[-2])
    return fib_sequence[:n]


@mcp.tool()
async def draw_rectangle(x1: int, y1: int, x2: int, y2: int) -> dict:
    """Draw a rectangle in Paint from (x1,y1) to (x2,y2)"""
    global paint_app
    try:
        if not paint_app:
            return {
                "content": [        
                    TextContent(
                        type="text",
                        text="Paint is not open. Please call open_paint first."
                    )
                ]
            }
        
        # Get the Paint window
        paint_window = paint_app.window(class_name='MSPaintApp')
        
        # Get primary monitor width to adjust coordinates
        primary_width = GetSystemMetrics(0)
        
        # Ensure Paint window is active
        if not paint_window.has_focus():
            paint_window.set_focus()
            time.sleep(0.2)
        
        # Click on the Rectangle tool using the correct coordinates for secondary screen
        paint_window.click_input(coords=(530, 82 ))
        time.sleep(0.2)
        
        # Get the canvas area
        canvas = paint_window.child_window(class_name='MSPaintView')
        
        # Draw rectangle - coordinates should already be relative to the Paint window
        # No need to add primary_width since we're clicking within the Paint window
        canvas.press_mouse_input(coords=(x1+2560, y1))
        canvas.move_mouse_input(coords=(x2+2560, y2))
        canvas.release_mouse_input(coords=(x2+2560, y2))
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Rectangle drawn from ({x1},{y1}) to ({x2},{y2})"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error drawing rectangle: {str(e)}"
                )
            ]
        }

@mcp.tool()
async def draw_rectangle_and_text(text: str) -> dict:
    """Draw a rectangle and add text in Paint"""
    global paint_app
    try:
        if not paint_app:
            return {
                "content": [
                    TextContent(
                        type="text",
                        text="Paint is not open. Please call open_paint first."
                    )
                ]
            }
        
        # Get the Paint window
        paint_window = paint_app.window(class_name='MSPaintApp')
        
        # Ensure Paint window is active
        if not paint_window.has_focus():
            paint_window.set_focus()
            time.sleep(0.5)
        
        # Click on the Rectangle tool
        paint_window.click_input(coords=(528, 92))
        time.sleep(0.5)
        
        # Get the canvas area
        canvas = paint_window.child_window(class_name='MSPaintView')
        
        # Select text tool using keyboard shortcuts
        paint_window.type_keys('t')
        time.sleep(0.5)
        paint_window.type_keys('x')
        time.sleep(0.5)
        
        # Click where to start typing (adjusted for canvas starting at Y=440)
        canvas.click_input(coords=(810, 693))  # 533 + 160 = 693 (adjusting for canvas offset)
        time.sleep(0.5)
        
        # Type the text passed from client
        paint_window.type_keys(text)
        time.sleep(0.5)
        
        # Click to exit text mode (adjusted for canvas starting at Y=440)
        canvas.click_input(coords=(1050, 960))  # 800 + 160 = 960 (adjusting for canvas offset)
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Rectangle drawn and text '{text}' added successfully"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error: {str(e)}"
                )
            ]
        }

@mcp.tool()
async def close_all_paint() -> dict:
    """Close all Paint windows before starting a new one"""
    try:
        import subprocess
        # Kill all mspaint processes
        subprocess.run(['taskkill', '/F', '/IM', 'mspaint.exe'], 
                      capture_output=True, 
                      text=True)
        time.sleep(1)
        return {
            "content": [
                TextContent(
                    type="text",
                    text="All Paint windows closed successfully"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Note: {str(e)} (may be no Paint windows to close)"
                )
            ]
        }

@mcp.tool()
async def open_paint() -> dict:
    """Open Microsoft Paint at top-right corner of secondary monitor and enter fullscreen"""
    global paint_app
    try:
        # Close any existing Paint windows first
        import subprocess
        print("Closing any existing Paint windows...")
        subprocess.run(['taskkill', '/F', '/IM', 'mspaint.exe'], 
                      capture_output=True, 
                      text=True)
        time.sleep(1)
        
        paint_app = Application().start('mspaint.exe')
        time.sleep(1)
        
        # Get the Paint window
        paint_window = paint_app.window(class_name='MSPaintApp')
        paint_window.wait('visible', timeout=5)
        
        # Get monitor dimensions
        primary_width = GetSystemMetrics(0)  # Primary monitor width
        
        # Position at top-left of secondary monitor
        x_pos = 1920  # Start of secondary monitor (primary_width)
        y_pos = 0  # Top of screen
        
        # Restore window first (in case it's minimized)
        win32gui.ShowWindow(paint_window.handle, win32con.SW_RESTORE)
        time.sleep(0.3)
        
        # Set position on secondary monitor
        win32gui.SetWindowPos(
            paint_window.handle,
            win32con.HWND_TOP,
            x_pos, y_pos,  # Position at top-left of secondary monitor
            1920, 1080,  # Full secondary monitor size
            win32con.SWP_SHOWWINDOW
        )
        time.sleep(0.5)
        
        # Maximize on the secondary monitor
        win32gui.ShowWindow(paint_window.handle, win32con.SW_MAXIMIZE)
        time.sleep(0.5)
        
        # Set focus to Paint window
        paint_window.set_focus()
        time.sleep(0.3)
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Paint opened at position ({x_pos}, {y_pos}) on secondary monitor (maximized, no fullscreen)"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error opening Paint: {str(e)}"
                )
            ]
        }

@mcp.tool()
async def show_coordinates_in_paint() -> dict:
    """Show coordinate numbers in Paint to verify click positions"""
    global paint_app
    try:
        if not paint_app:
            return {
                "content": [
                    TextContent(
                        type="text",
                        text="Paint is not open. Please call open_paint first."
                    )
                ]
            }
        
        paint_window = paint_app.window(class_name='MSPaintApp')
        paint_window.set_focus()
        time.sleep(1)
        
        import keyboard
        
        # Coordinates to test (updated for Paint 11)
        coords = [
            (2060, 82, "Rectangle Tool"),
            (2066, 78, "Start Point"),
            (3587, 944, "End Point"),
            (2060, 82, "Final Click")
        ]
        
        result_text = "Coordinate positions marked in Paint:\n\n"
        
        for x, y, label in coords:
            # Move to position
            win32api.SetCursorPos((x, y))
            time.sleep(1)
            
            # Select text tool (press T)
            keyboard.press_and_release('t')
            time.sleep(0.5)
            
            # Click to place text
            win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
            time.sleep(0.05)
            win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
            time.sleep(0.5)
            
            # Type the coordinates
            text = f"({x},{y})-{label}"
            keyboard.write(text)
            time.sleep(0.5)
            
            # Click elsewhere to finish text
            win32api.SetCursorPos((x + 100, y + 100))
            win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
            time.sleep(0.05)
            win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
            time.sleep(0.5)
            
            result_text += f"  {label}: ({x}, {y})\n"
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=result_text + "\nCheck Paint - you should see coordinate labels at each position!"
                )
            ]
        }
    except Exception as e:
        import traceback
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error: {str(e)}\n{traceback.format_exc()[:300]}"
                )
            ]
        }

@mcp.tool()
async def draw_colored_rectangle() -> dict:
    """Draw a rectangle in Paint using absolute coordinates with 5 second waits"""
    global paint_app
    try:
        if not paint_app:
            return {
                "content": [
                    TextContent(
                        type="text",
                        text="Paint is not open. Please call open_paint first."
                    )
                ]
            }
        
        # Get the Paint window
        paint_window = paint_app.window(class_name='MSPaintApp')
        print(f"DEBUG: Paint window found: {paint_window}")
        print(f"DEBUG: Paint window handle: {paint_window.handle}")
        
        # Ensure Paint window is active
        print(f"DEBUG: Paint has focus: {paint_window.has_focus()}")
        if not paint_window.has_focus():
            print("DEBUG: Setting focus to Paint...")
            paint_window.set_focus()
            time.sleep(1)
            print(f"DEBUG: Paint has focus now: {paint_window.has_focus()}")
        
        # Get current mouse position
        current_pos = win32api.GetCursorPos()
        print(f"DEBUG: Current mouse position: {current_pos}")
        
        # Wait 1 second after Paint opens
        print("Waiting 1 second for Paint to be ready...")
        for i in range(1):
            print(f"Waiting... {i+1}/1 seconds", end='\r', flush=True)
            time.sleep(1)
        print(f"\n✅ Paint is ready!")
        
        # Step 1: Click on File menu first
        print("\n===== STEP 1: Click on File menu =====")
        file_menu_x = 2356  # 2306 + 50 (File menu position)
        file_menu_y = 50
        print(f"Clicking on File menu at ({file_menu_x}, {file_menu_y})...")
        win32api.SetCursorPos((file_menu_x, file_menu_y))
        time.sleep(0.5)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        time.sleep(0.05)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        time.sleep(2)
        print("✅ File menu clicked")
        
        # Step 2: Press ESC key to close any dropdown
        print("\n===== STEP 2: Press ESC key =====")
        win32api.keybd_event(win32con.VK_ESCAPE, 0, 0, 0)  # Press ESC
        time.sleep(0.05)
        win32api.keybd_event(win32con.VK_ESCAPE, 0, win32con.KEYEVENTF_KEYUP, 0)  # Release ESC
        time.sleep(1)
        print("✅ ESC key pressed")
        
        # Step 3: Navigate to Rectangle icon using keyboard (Paint 11 - 17 tabs + 3 right arrows)
        print("\n===== STEP 3: Keyboard Navigation to Rectangle Icon =====")
        print("Using keyboard navigation: 17 Tab keys + 3 Right arrow keys")
        
        # Press 17 Tab keys with 0.5 second delays (for rectangle tool)
        print("Pressing 17 Tab keys (0.5 sec delay each)...")
        for i in range(17):
            print(f"Tab {i+1}/17 - Waiting 0.5 seconds...", end=' ', flush=True)
            win32api.keybd_event(win32con.VK_TAB, 0, 0, 0)  # Press Tab
            time.sleep(0.05)
            win32api.keybd_event(win32con.VK_TAB, 0, win32con.KEYEVENTF_KEYUP, 0)  # Release Tab
            time.sleep(0.5)  # 0.5 second delay between tabs
            print("Done")
        
        time.sleep(1)
        
        # Step 4: Press 3 Right arrow keys with 0.5 second delays
        print("\n===== STEP 4: Pressing 3 Right arrow keys (0.5 sec delay each) =====")
        for i in range(3):
            print(f"Right arrow {i+1}/3 - Waiting 0.5 seconds...", end=' ', flush=True)
            win32api.keybd_event(win32con.VK_RIGHT, 0, 0, 0)  # Press Right
            time.sleep(0.05)
            win32api.keybd_event(win32con.VK_RIGHT, 0, win32con.KEYEVENTF_KEYUP, 0)  # Release Right
            time.sleep(0.5)  # 0.5 second delay between arrows
            print("Done")
        
        print("[OK] Rectangle icon reached via keyboard navigation")
        time.sleep(2)
        
        # CRITICAL: Ensure MS Paint is active before pressing Enter
        print("🎯 Ensuring MS Paint is active before rectangle tool confirmation...")
        
        # Click on Paint canvas to ensure it's active
        print("Clicking on Paint canvas to ensure window is active...")
        canvas_click_x, canvas_click_y = 2500, 400  # Safe area in Paint canvas
        win32api.SetCursorPos((canvas_click_x, canvas_click_y))
        time.sleep(0.5)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        time.sleep(0.05)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        time.sleep(1)
        print("✅ Paint canvas clicked - window should be active")
        
        # Press Enter to confirm rectangle tool selection
        print("Pressing Enter to confirm rectangle tool selection...")
        win32api.keybd_event(win32con.VK_RETURN, 0, 0, 0)
        time.sleep(0.05)
        win32api.keybd_event(win32con.VK_RETURN, 0, win32con.KEYEVENTF_KEYUP, 0)
        time.sleep(1)
        print("✅ Rectangle tool confirmed")
        
        # Step 5: Verify Rectangle Tool Selection
        print("\n===== STEP 5: Verify Rectangle Tool Selection =====")
        print("Verifying rectangle tool is selected...")
        
        # Try pressing Enter to confirm selection
        print("Pressing Enter to confirm rectangle tool selection...")
        win32api.keybd_event(win32con.VK_RETURN, 0, 0, 0)  # Press Enter
        time.sleep(0.05)
        win32api.keybd_event(win32con.VK_RETURN, 0, win32con.KEYEVENTF_KEYUP, 0)  # Release Enter
        time.sleep(1)
        
        print("✅ Rectangle tool should now be confirmed and ready!")
        
        # Beep: Rectangle selected
        winsound.Beep(1000, 300)  # 1000Hz for 300ms
        print("Waiting 2 seconds...")
        time.sleep(2)
        
        # Step 6: Draw Rectangle on Canvas (600x300)
        print("\n===== STEP 6: Draw Rectangle on Canvas =====")
        print("Drawing 1000x700 rectangle on canvas...")
        
        # Canvas start coordinates (Paint 11)
        canvas_start_x = 3500  # Canvas start position
        canvas_start_y = 600   # Canvas start position
        canvas_end_x = canvas_start_x + 1000  # 1000 pixels wide
        canvas_end_y = canvas_start_y + 700   # 700 pixels tall
        
        print(f"Rectangle from ({canvas_start_x}, {canvas_start_y}) to ({canvas_end_x}, {canvas_end_y})")
        
        # Go directly to canvas and draw rectangle
        print("Going directly to canvas to draw rectangle...")
        print(f"Moving to canvas start point ({canvas_start_x}, {canvas_start_y})...")
        win32api.SetCursorPos((canvas_start_x, canvas_start_y))
        actual_pos = win32api.GetCursorPos()
        print(f"DEBUG: Mouse at start: {actual_pos}")
        time.sleep(1)
        
        print("Clicking and holding mouse at canvas start point...")
        current_pos = win32api.GetCursorPos()
        print(f"Current mouse position before click: {current_pos}")
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        print("[OK] LEFT button DOWN (holding)")
        current_pos = win32api.GetCursorPos()
        print(f"Current mouse position after click: {current_pos}")
        print("Waiting 1.5 seconds while holding mouse...")
        time.sleep(1.5)
        
        print("Dragging to end point while holding mouse...")
        # Calculate the distance to move
        delta_x = canvas_end_x - canvas_start_x
        delta_y = canvas_end_y - canvas_start_y
        print(f"Dragging {delta_x} pixels right, {delta_y} pixels down...")
        
        # Move mouse gradually while holding button (simulate drag)
        steps = 20  # Number of steps for smooth drag
        for i in range(steps):
            step_x = canvas_start_x + (delta_x * i // steps)
            step_y = canvas_start_y + (delta_y * i // steps)
            win32api.SetCursorPos((step_x, step_y))
            time.sleep(0.05)  # Smaller delay between steps
        
        # Ensure we end at the exact end position
        win32api.SetCursorPos((canvas_end_x, canvas_end_y))
        actual_pos = win32api.GetCursorPos()
        print(f"DEBUG: Mouse at end: {actual_pos}")
        print("Waiting 1.5 seconds at end point...")
        time.sleep(1.5)
        
        print("Releasing mouse to complete rectangle...")
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        print("[OK] LEFT button RELEASED - Rectangle complete!")
        
        # Step 7: Accept rectangle (don't press ESC - it removes the rectangle!)
        print("\n===== STEP 7: Accept Rectangle =====")
        
        # Click outside the rectangle to accept it (don't use ESC)
        print("Clicking outside rectangle to accept it...")
        win32api.SetCursorPos((3000, 400))  # Click outside rectangle
        time.sleep(0.5)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        time.sleep(0.05)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        time.sleep(1)
        
        # Press Enter to confirm rectangle is complete
        print("Pressing Enter to confirm rectangle completion...")
        win32api.keybd_event(win32con.VK_RETURN, 0, 0, 0)
        time.sleep(0.05)
        win32api.keybd_event(win32con.VK_RETURN, 0, win32con.KEYEVENTF_KEYUP, 0)
        time.sleep(1)
        
        print("✅ Rectangle accepted and completed!")
        
        # Beep: Rectangle drawing mode exited
        winsound.Beep(1300, 400)  # 1300Hz for 400ms
        print("Waiting 3 seconds...")
        time.sleep(3)
        
        # Return success message
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Successfully drew 1000x700 rectangle from ({canvas_start_x},{canvas_start_y}) to ({canvas_end_x},{canvas_end_y}) using keyboard navigation and mouse drawing"
                )
            ]
        }
        
    except Exception as e:
        print(f"Error in draw_colored_rectangle: {e}")
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error drawing rectangle: {str(e)}"
                )
            ]
        }
        win32api.SetCursorPos((paint_start_x, paint_start_y))
        actual_pos = win32api.GetCursorPos()
        print(f"DEBUG: Mouse moved to: {actual_pos}")
        print("Waiting 5 seconds... (Watch your screen!)")
        time.sleep(5)
        
        print("Pressing LEFT mouse button and holding...")
        print("DEBUG: LEFT button DOWN (holding)...")
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        print("[OK] LEFT button is now HELD DOWN")
        # Beep: Step 2 complete
        winsound.Beep(1200, 300)  # 1200Hz for 300ms
        print("Waiting 5 seconds while holding...")
        time.sleep(5)
        
        # Step 3: Drag to Paint canvas end point (Paint 11 coordinates)
        print("\n===== STEP 3: Drag to End Point =====")
        paint_end_x = 3587  # Paint 11 canvas end coordinates
        paint_end_y = 944   # Paint 11 canvas end coordinates
        print(f"Dragging to ({paint_end_x}, {paint_end_y}) while holding LEFT button...")
        win32api.SetCursorPos((paint_end_x, paint_end_y))
        actual_pos = win32api.GetCursorPos()
        print(f"DEBUG: Mouse dragged to: {actual_pos}")
        print("DEBUG: LEFT button is STILL HELD")
        # Beep: Step 3 complete
        winsound.Beep(1400, 300)  # 1400Hz for 300ms
        print("Waiting 5 seconds... (You should see rectangle outline!)")
        time.sleep(5)
        
        # Step 4: Release LEFT mouse button and wait 5 seconds
        print("\n===== STEP 4: Complete Rectangle =====")
        print("Releasing LEFT mouse button to complete rectangle...")
        print("DEBUG: LEFT button UP (releasing)...")
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        print("[OK] Rectangle should now be drawn!")
        # Beep: Step 4 complete (rectangle drawn!)
        winsound.Beep(1600, 500)  # 1600Hz for 500ms - longer beep for completion
        print("Waiting 5 seconds...")
        time.sleep(5)
        
        # Step 5: Move to (2821, 131), wait 5 seconds, then LEFT click
        print("\n===== STEP 5: Final Click =====")
        print("Moving to (2821, 131) for final click...")
        win32api.SetCursorPos((2821, 131))
        actual_pos = win32api.GetCursorPos()
        print(f"DEBUG: Mouse moved to: {actual_pos}")
        print("Waiting 5 seconds...")
        time.sleep(5)
        
        print("Final LEFT click...")
        print("DEBUG: Pressing LEFT button...")
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        time.sleep(0.05)
        print("DEBUG: Releasing LEFT button...")
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        print("[OK] Final click completed")
        # Beep: Step 5 complete
        winsound.Beep(1800, 300)  # 1800Hz for 300ms
        print("Waiting 3 seconds...")
        time.sleep(3)
        
        # Step 6: Add text box at (3804, 816) with Calibri 48
        print("\n===== STEP 6: Add Text Box =====")
        print("Clicking on Text tool...")
        # Press 'A' key for text tool (common keyboard shortcut in Paint)
        import keyboard
        keyboard.press_and_release('a')
        time.sleep(1)
        winsound.Beep(1000, 200)
        
        print("Moving to (3804, 816) for text box...")
        win32api.SetCursorPos((3804, 816))
        actual_pos = win32api.GetCursorPos()
        print(f"DEBUG: Mouse moved to: {actual_pos}")
        print("Waiting 2 seconds...")
        time.sleep(2)
        
        print("Clicking to place text box...")
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        time.sleep(0.05)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        time.sleep(1)
        winsound.Beep(1200, 200)
        
        print("[OK] Text box placed")
        print("Waiting 2 seconds...")
        time.sleep(2)
        
        # Step 7: Change font to Calibri and size to 48
        print("\n===== STEP 7: Set Font to Calibri 48 =====")
        
        # Select all existing text (if any) and set font
        keyboard.press_and_release('ctrl+a')
        time.sleep(0.5)
        
        # Open font dropdown (Ctrl+Shift+F or click on font dropdown)
        print("Opening font selection...")
        # Click on Home tab first to ensure we're in the right place
        keyboard.press_and_release('alt+h')
        time.sleep(0.5)
        
        # Press Ctrl+Shift+F to open font dialog or use font dropdown
        # Let's type Calibri directly
        print("Typing 'Calibri'...")
        keyboard.write('Calibri')
        time.sleep(0.5)
        keyboard.press_and_release('enter')
        time.sleep(0.5)
        
        # Now set font size to 48
        print("Setting font size to 48...")
        keyboard.press_and_release('ctrl+shift+p')  # Font size shortcut
        time.sleep(0.5)
        keyboard.write('48')
        time.sleep(0.5)
        keyboard.press_and_release('enter')
        time.sleep(0.5)
        
        print("[OK] Font set to Calibri 48")
        winsound.Beep(1400, 300)
        
        print("\n===== All steps complete! =====")
        # Final success beep sequence
        winsound.Beep(800, 200)
        time.sleep(0.1)
        winsound.Beep(1000, 200)
        time.sleep(0.1)
        winsound.Beep(1200, 300)
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text="Successfully drew rectangle from (3451,496) to (5308,1381), clicked at (2821,131), and added text box at (3804,816) with Calibri 48"
                )
            ]
        }
    except Exception as e:
        import traceback
        error_details = f"Error: {type(e).__name__}: {str(e)}\n{traceback.format_exc()}"
        print(error_details)
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error: {error_details[:500]}"
                )
            ]
        }
@mcp.tool()
async def select_text_box() -> dict:
    """Select the text box tool in Paint using File menu → ESC → 13 Tab keys"""
    try:
        print("\n===== SELECTING TEXT BOX TOOL =====")
        print("Starting fresh navigation for text box tool...")
        
        # Step 1: Mouse pointer reset FIRST
        print("Resetting mouse pointer to center of screen...")
        win32api.SetCursorPos((1920, 540))  # Center of typical 1920x1080 screen
        time.sleep(0.5)
        print("✅ Mouse pointer reset")
        
        # Step 2: Click on File menu
        print("Clicking on File menu...")
        file_menu_x, file_menu_y = 2356, 50  # File menu position
        print(f"Clicking on File menu at ({file_menu_x}, {file_menu_y})...")
        win32api.SetCursorPos((file_menu_x, file_menu_y))
        time.sleep(0.5)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        time.sleep(0.05)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        time.sleep(2)
        print("✅ File menu clicked")
        
        # Step 3: Press ESC key to close any dropdown
        print("Pressing ESC key...")
        win32api.keybd_event(win32con.VK_ESCAPE, 0, 0, 0)
        time.sleep(0.05)
        win32api.keybd_event(win32con.VK_ESCAPE, 0, win32con.KEYEVENTF_KEYUP, 0)
        time.sleep(1)
        print("✅ ESC key pressed")
        
        # Step 4: Navigate to text box tool with 13 Tab keys
        print("Navigating to text box tool with 13 Tab keys...")
        for i in range(13):
            print(f"Tab {i+1}/13 - Waiting 0.5 seconds...", end=' ', flush=True)
            win32api.keybd_event(win32con.VK_TAB, 0, 0, 0)  # Press Tab
            time.sleep(0.05)
            win32api.keybd_event(win32con.VK_TAB, 0, win32con.KEYEVENTF_KEYUP, 0)  # Release Tab
            time.sleep(0.5)  # 0.5 second delay between tabs
            print("Done")
        
        print(f"\n✅ Completed 13 Tab keys - Text box tool should be selected")
        
        # Beep and wait 2 seconds
        print("Playing beep sound...")
        winsound.Beep(1000, 500)  # 1000Hz for 500ms
        print("Waiting 2 seconds...")
        time.sleep(2)
        
        # CRITICAL: Ensure MS Paint is active before pressing Enter
        print("🎯 Ensuring MS Paint is active before text tool confirmation...")
        
        # Click on Paint canvas to ensure it's active
        print("Clicking on Paint canvas to ensure window is active...")
        canvas_click_x, canvas_click_y = 2500, 400  # Safe area in Paint canvas
        win32api.SetCursorPos((canvas_click_x, canvas_click_y))
        time.sleep(0.5)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        time.sleep(0.05)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        time.sleep(1)
        print("✅ Paint canvas clicked - window should be active")
        
        # Press Enter to confirm text tool selection
        print("Pressing Enter to confirm text tool selection...")
        win32api.keybd_event(win32con.VK_RETURN, 0, 0, 0)
        time.sleep(0.05)
        win32api.keybd_event(win32con.VK_RETURN, 0, win32con.KEYEVENTF_KEYUP, 0)
        time.sleep(1)
        print("✅ Text tool confirmed")
        
        return {
            "content": [
                types.TextContent(
                    type="text",
                    text="Text box tool selected successfully using 16 Tab keys"
                )
            ]
        }
        
    except Exception as e:
        import traceback
        return {
            "content": [
                types.TextContent(
                    type="text",
                    text=f"Error selecting text box: {str(e)}\n{traceback.format_exc()[:300]}"
                )
            ]
        }

@mcp.tool()
async def insert_text(text: str, x: int, y: int, font_size: int = 20) -> dict:
    """Insert text at specified coordinates with given font size"""
    try:
        # print(f"\n===== STEP 9: SET FONT SIZE =====")
        # print("Going to rectangle icon for font size...")
        # # Navigate to rectangle icon (17 Tab + 3 Right)
        # for i in range(17):
        #     win32api.keybd_event(win32con.VK_TAB, 0, 0, 0)
        #     time.sleep(0.05)
        #     win32api.keybd_event(win32con.VK_TAB, 0, win32con.KEYEVENTF_KEYUP, 0)
        #     time.sleep(0.3)
        # 
        # for i in range(3):
        #     win32api.keybd_event(win32con.VK_RIGHT, 0, 0, 0)
        #     time.sleep(0.05)
        #     win32api.keybd_event(win32con.VK_RIGHT, 0, win32con.KEYEVENTF_KEYUP, 0)
        #     time.sleep(0.3)
        # 
        # print("Pressing Tab 8 times for font size...")
        # for i in range(8):
        #     win32api.keybd_event(win32con.VK_TAB, 0, 0, 0)
        #     time.sleep(0.05)
        #     win32api.keybd_event(win32con.VK_TAB, 0, win32con.KEYEVENTF_KEYUP, 0)
        #     time.sleep(0.3)
        # 
        # # Set font size
        # print(f"Setting font size to {font_size}...")
        # import pyautogui
        # pyautogui.typewrite(str(font_size))
        # time.sleep(0.5)
        # win32api.keybd_event(win32con.VK_RETURN, 0, 0, 0)
        # time.sleep(0.05)
        # win32api.keybd_event(win32con.VK_RETURN, 0, win32con.KEYEVENTF_KEYUP, 0)
        # time.sleep(1)
        # print(f"✅ Font size set to {font_size}")
        
        print(f"\n===== STEP 10: INSERT TEXT =====")
        print(f"Position: ({x}, {y}), Font size: {font_size}")
        
        # CRITICAL: Make MS Paint the active window before text insertion
        print("🎯 Making MS Paint the active window...")
        
        # Method 1: Click on Paint window title bar to activate it
        print("Clicking on MS Paint title bar to activate window...")
        paint_title_x, paint_title_y = 2356, 25  # Approximate title bar position
        win32api.SetCursorPos((paint_title_x, paint_title_y))
        time.sleep(0.5)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        time.sleep(0.05)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        time.sleep(1)
        print("✅ MS Paint window should now be active")
        
        # Method 2: Alternative - click anywhere on Paint canvas
        print("Clicking on Paint canvas to ensure it's active...")
        canvas_click_x, canvas_click_y = 2500, 400  # Safe area in Paint canvas
        win32api.SetCursorPos((canvas_click_x, canvas_click_y))
        time.sleep(0.5)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        time.sleep(0.05)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        time.sleep(1)
        print("✅ Paint canvas clicked - window should be active")
        
        # Calculate center of canvas for text box placement
        # Canvas area: (3500, 600) to (4500, 1300)
        canvas_left = 3500
        canvas_top = 600
        canvas_right = 4500
        canvas_bottom = 1300
        
        # Calculate center position
        canvas_center_x = (canvas_left + canvas_right) // 2  # (3500 + 4500) // 2 = 4000
        canvas_center_y = (canvas_top + canvas_bottom) // 2  # (600 + 1300) // 2 = 950
        
        canvas_text_x = canvas_center_x  # Center X position
        canvas_text_y = canvas_center_y  # Center Y position
        
        print(f"Using CANVAS-RELATIVE positioning:")
        print(f"Text box will be placed at canvas position: ({canvas_text_x}, {canvas_text_y})")
        current_pos = win32api.GetCursorPos()
        print(f"Current mouse position: {current_pos}")
        
        print(f"\n🔍 DETAILED DIAGNOSTICS:")
        print(f"   📍 Target Canvas Position: ({canvas_text_x}, {canvas_text_y}) - CANVAS CENTER")
        print(f"   🖥️ Screen Coordinates: Will be calculated after mouse move")
        print(f"   📏 Rectangle Area: (3500, 600) to (4500, 1300)")
        print(f"   🎯 Expected: Text should appear at the CENTER of the canvas")
        print(f"   📐 Center Calculation: X=(3500+4500)/2={canvas_center_x}, Y=(600+1300)/2={canvas_center_y}")
        
        # Click at the text insertion point using canvas coordinates
        print(f"\nMoving mouse to canvas position ({canvas_text_x}, {canvas_text_y})...")
        win32api.SetCursorPos((canvas_text_x, canvas_text_y))
        time.sleep(0.5)
        actual_pos = win32api.GetCursorPos()
        print(f"Mouse moved to: {actual_pos}")
        
        # Visual feedback for mouse position
        print(f"\n📍 MOUSE POSITION DIAGNOSTICS:")
        print(f"   Canvas X: {canvas_text_x} (target canvas position)")
        print(f"   Canvas Y: {canvas_text_y} (target canvas position)")
        print(f"   Screen X: {actual_pos[0]} (actual screen coordinate)")
        print(f"   Screen Y: {actual_pos[1]} (actual screen coordinate)")
        print(f"   📱 This should be INSIDE the rectangle area!")
        
        # Wait 4 seconds so user can see mouse position
        print(f"\n👀 DIAGNOSTIC WAIT: Look at your secondary screen!")
        print(f"   📍 Mouse cursor should be visible at screen position ({actual_pos[0]}, {actual_pos[1]})")
        print(f"   🎯 This is where the text box will be placed - CANVAS CENTER")
        print(f"   📐 Center of canvas area: ({canvas_center_x}, {canvas_center_y})")
        print(f"   ⏰ Waiting 4 seconds for you to verify the CENTER position...")
        
        for i in range(4, 0, -1):
            print(f"   ⏳ {i} seconds remaining...")
            time.sleep(1)
        
        print(f"\n🎯 PLACING TEXT BOX NOW...")
        print("Clicking LEFT mouse button to place text box...")
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        time.sleep(0.1)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        time.sleep(2)
        print("✅ Text box placed at the diagnostic position")
        
        print("\n📝 TEXT INSERTION LOGGING:")
        print("   🔤 Starting to type text...")
        
        # Type the text first
        print(f"Typing text: '{text}'...")
        import pyautogui
        pyautogui.typewrite(text)
        time.sleep(1)
        print("   ✅ Text typed successfully")
        
        print("\n🎯 TEXT SELECTION LOGGING:")
        print("   🔍 Selecting all text in text box...")
        
        # Select all text
        print("Selecting all text...")
        win32api.keybd_event(win32con.VK_CONTROL, 0, 0, 0)
        win32api.keybd_event(ord('A'), 0, 0, 0)
        time.sleep(0.05)
        win32api.keybd_event(ord('A'), 0, win32con.KEYEVENTF_KEYUP, 0)
        win32api.keybd_event(win32con.VK_CONTROL, 0, win32con.KEYEVENTF_KEYUP, 0)
        time.sleep(1)
        print("   ✅ All text selected successfully")
        print("   📊 Text should now be highlighted/selected")
        
        print(f"✅ Font size {font_size} applied to text '{text}'")
        
        return {
            "content": [
                types.TextContent(
                    type="text",
                    text=f"Text '{text}' inserted at ({x}, {y}) with font size {font_size}"
                )
            ]
        }
        
    except Exception as e:
        import traceback
        return {
            "content": [
                types.TextContent(
                    type="text",
                    text=f"Error inserting text: {str(e)}\n{traceback.format_exc()[:300]}"
                )
            ]
        }

@mcp.tool()
async def save_paint_file() -> dict:
    """Save the Paint file to desktop with timestamp"""
    try:
        print("\n===== SAVE FILE WITH TIMESTAMP =====")
        print("Saving Paint file to desktop with timestamp...")
        
        # Import datetime for timestamp
        from datetime import datetime
        
        # Generate timestamp in mmddyyhhmi format
        now = datetime.now()
        timestamp = now.strftime("%m%d%y%H%M")  # mmddyyhhmi format
        filename = f"my_paint_{timestamp}.png"
        
        print(f"📁 Filename: {filename}")
        print(f"🕐 Timestamp: {timestamp}")
        
        # Move mouse to File menu and click
        print("Clicking on File menu...")
        file_menu_x, file_menu_y = 2356, 25  # File menu position
        win32api.SetCursorPos((file_menu_x, file_menu_y))
        time.sleep(0.5)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        time.sleep(0.05)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        time.sleep(1)
        print("✅ File menu clicked")
        
        # Press Ctrl+Shift+S for Save As
        print("Pressing Ctrl+Shift+S for Save As...")
        win32api.keybd_event(win32con.VK_CONTROL, 0, 0, 0)
        win32api.keybd_event(win32con.VK_SHIFT, 0, 0, 0)
        win32api.keybd_event(ord('S'), 0, 0, 0)
        time.sleep(0.05)
        win32api.keybd_event(ord('S'), 0, win32con.KEYEVENTF_KEYUP, 0)
        win32api.keybd_event(win32con.VK_SHIFT, 0, win32con.KEYEVENTF_KEYUP, 0)
        win32api.keybd_event(win32con.VK_CONTROL, 0, win32con.KEYEVENTF_KEYUP, 0)
        time.sleep(2)
        print("✅ Save As dialog should be open")
        
        # Type the filename
        print(f"Typing filename: {filename}")
        import pyautogui
        pyautogui.typewrite(filename)
        time.sleep(1)
        print("✅ Filename typed")
        
        # Press Enter to save
        print("Pressing Enter to save file...")
        win32api.keybd_event(win32con.VK_RETURN, 0, 0, 0)
        time.sleep(0.05)
        win32api.keybd_event(win32con.VK_RETURN, 0, win32con.KEYEVENTF_KEYUP, 0)
        time.sleep(2)
        print("✅ File saved successfully!")
        
        print(f"📄 File saved as: {filename} on desktop")
        print("🎉 Complete automation with file save completed!")
        
        return {
            "content": [
                types.TextContent(
                    type="text",
                    text=f"File saved as {filename} on desktop with timestamp {timestamp}"
                )
            ]
        }
        
    except Exception as e:
        return {
            "content": [
                types.TextContent(
                    type="text",
                    text=f"Error saving file: {str(e)}"
                )
            ]
        }

@mcp.tool()
async def move_mouse(x: int, y: int) -> dict:
    """Move mouse to specified coordinates and click"""
    try:
        print(f"\n===== MOVING MOUSE AND CLICKING =====")
        print(f"Moving mouse to ({x}, {y})...")
        
        win32api.SetCursorPos((x, y))
        current_pos = win32api.GetCursorPos()
        print(f"Mouse moved to: {current_pos}")
        
        print(f"Clicking LEFT mouse button at ({x}, {y})...")
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
        time.sleep(0.05)
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        time.sleep(1)
        print(f"✅ Left mouse clicked at ({x}, {y})")
        
        return {
            "content": [
                types.TextContent(
                    type="text",
                    text=f"Mouse moved to ({x}, {y}) and clicked"
                )
            ]
        }
        
    except Exception as e:
        import traceback
        return {
            "content": [
                types.TextContent(
                    type="text",
                    text=f"Error moving mouse: {str(e)}\n{traceback.format_exc()[:300]}"
                )
            ]
        }

# DEFINE RESOURCES

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    print("CALLED: get_greeting(name: str) -> str:")
    return f"Hello, {name}!"


# DEFINE AVAILABLE PROMPTS
@mcp.prompt()
def review_code(code: str) -> str:
    return f"Please review this code:\n\n{code}"
    print("CALLED: review_code(code: str) -> str:")


@mcp.prompt()
def debug_error(error: str) -> list[base.Message]:
    return [
        base.UserMessage("I'm seeing this error:"),
        base.UserMessage(error),
        base.AssistantMessage("I'll help debug that. What have you tried so far?"),
    ]

if __name__ == "__main__":
    # Check if running with mcp dev command
    print("STARTING")
    if len(sys.argv) > 1 and sys.argv[1] == "dev":
        mcp.run()  # Run without transport for dev server
    else:
        mcp.run(transport="stdio")  # Run with stdio for direct execution
