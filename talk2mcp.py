import os
from dotenv import load_dotenv
from mcp import ClientSession, StdioServerParameters, types
from mcp.client.stdio import stdio_client
import asyncio
from google import genai
from concurrent.futures import TimeoutError
from functools import partial

# Load environment variables from .env file
load_dotenv()

# Access your API key and initialize Gemini client correctly
# Get API key with helpful error message if not found
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found! Please add it to your .env file.\n"
        "Get your key from: https://aistudio.google.com/apikey"
    )

client = genai.Client(api_key=GEMINI_API_KEY)

max_iterations = 3
last_response = None
iteration = 0
iteration_response = []

async def generate_with_timeout(client, prompt, timeout=10):
    """Generate content with a timeout"""
    print("Starting LLM generation...")
    try:
        # Convert the synchronous generate_content call to run in a thread
        loop = asyncio.get_event_loop()
        response = await asyncio.wait_for(
            loop.run_in_executor(
                None, 
                lambda: client.models.generate_content(
                    model="gemini-2.0-flash",
                    contents=prompt
                )
            ),
            timeout=timeout
        )
        print("LLM generation completed")
        return response
    except TimeoutError:
        print("LLM generation timed out!")
        raise
    except Exception as e:
        print(f"Error in LLM generation: {e}")
        raise

def reset_state():
    """Reset all global variables to their initial state"""
    global last_response, iteration, iteration_response
    last_response = None
    iteration = 0
    iteration_response = []

async def main():
    reset_state()  # Reset at the start of main
    print("Starting main execution...")
    try:
        # Create a single MCP server connection
        print("Establishing connection to MCP server...")
        server_params = StdioServerParameters(
            command="python",
            args=["example_mcp_server.py"]
        )

        async with stdio_client(server_params) as (read, write):
            print("Connection established, creating session...")
            async with ClientSession(read, write) as session:
                print("Session created, initializing...")
                await session.initialize()
                
                # Get available tools
                print("Requesting tool list...")
                tools_result = await session.list_tools()
                tools = tools_result.tools
                print(f"Successfully retrieved {len(tools)} tools")
                

                # Create system prompt with available tools
                print("Creating system prompt...")
                print(f"Number of tools: {len(tools)}")
                
                try:
                    # First, let's inspect what a tool object looks like
                    # if tools:
                    #     print(f"First tool properties: {dir(tools[0])}")
                    #     print(f"First tool example: {tools[0]}")
                    
                    tools_description = []
                    for i, tool in enumerate(tools):
                        try:
                            # Get tool properties
                            params = tool.inputSchema
                            desc = getattr(tool, 'description', 'No description available')
                            name = getattr(tool, 'name', f'tool_{i}')
                            
                            # Format the input schema in a more readable way
                            if 'properties' in params:
                                param_details = []
                                for param_name, param_info in params['properties'].items():
                                    param_type = param_info.get('type', 'unknown')
                                    param_details.append(f"{param_name}: {param_type}")
                                params_str = ', '.join(param_details)
                            else:
                                params_str = 'no parameters'

                            tool_desc = f"{i+1}. {name}({params_str}) - {desc}"
                            tools_description.append(tool_desc)
                            print(f"Added description for tool: {tool_desc}")
                        except Exception as e:
                            print(f"Error processing tool {i}: {e}")
                            tools_description.append(f"{i+1}. Error processing tool")
                    
                    tools_description = "\n".join(tools_description)
                    print("Successfully created tools description")
                except Exception as e:
                    print(f"Error creating tools description: {e}")
                    tools_description = "Error loading tools"
                
                print("Created system prompt...")
#                import pdb; pdb.set_trace()
                
                system_prompt = f"""You are a math agent solving problems in iterations. You have access to various mathematical tools.

Available tools:
{tools_description}

You must respond with EXACTLY ONE line in one of these formats (no additional text):
1. For function calls:
   FUNCTION_CALL: function_name|param1|param2|...
   
2. For final answers:
   FINAL_ANSWER: [number]

Important:
- When a function returns multiple values, you need to process all of them
- Only give FINAL_ANSWER when you have completed all necessary calculations
- Do not repeat function calls with the same parameters

Examples:
- FUNCTION_CALL: add|5|3
- FUNCTION_CALL: strings_to_chars_to_int|INDIA
- FINAL_ANSWER: [42]

DO NOT include any explanations or additional text.
Your entire response should be a single line starting with either FUNCTION_CALL: or FINAL_ANSWER:"""

                query = """Find the ASCII values of characters in INDIA and then return sum of exponentials of those values. """
                print("Starting iteration loop...")
                
                # Use global iteration variables
                global iteration, last_response
                
                while iteration < max_iterations:
                    print(f"\n=== LLM DECISION LOG - Iteration {iteration + 1} ===")
                    if last_response is None:
                        current_query = query
                        print(f"Initial Query: {current_query}")
                    else:
                        current_query = current_query + "\n\n" + " ".join(iteration_response)
                        current_query = current_query + "  What should I do next?"
                        print(f"Updated Query: {current_query}")

                    # Get model's response with timeout
                    print("LLM is analyzing the query and planning next steps...")
                    prompt = f"{system_prompt}\n\nQuery: {current_query}"
                    try:
                        response = await generate_with_timeout(client, prompt)
                        response_text = response.text.strip()
                        print(f"LLM Response: {response_text}")
                        
                        # Find the FUNCTION_CALL line in the response
                        for line in response_text.split('\n'):
                            line = line.strip()
                            if line.startswith("FUNCTION_CALL:"):
                                response_text = line
                                break
                        
                        print(f"LLM Decision: {response_text}")
                        
                    except Exception as e:
                        print(f"Failed to get LLM response: {e}")
                        break


                    if response_text.startswith("FUNCTION_CALL:"):
                        _, function_info = response_text.split(":", 1)
                        parts = [p.strip() for p in function_info.split("|")]
                        func_name, params = parts[0], parts[1:]
                        
                        print(f"\nTOOL EXECUTION:")
                        print(f"   Function: {func_name}")
                        print(f"   Parameters: {params}")
                        print(f"   Raw function info: {function_info}")
                        
                        try:
                            # Find the matching tool to get its input schema
                            tool = next((t for t in tools if t.name == func_name), None)
                            if not tool:
                                print(f"DEBUG: Available tools: {[t.name for t in tools]}")
                                raise ValueError(f"Unknown tool: {func_name}")

                            print(f"DEBUG: Found tool: {tool.name}")
                            print(f"DEBUG: Tool schema: {tool.inputSchema}")

                            # Prepare arguments according to the tool's input schema
                            arguments = {}
                            schema_properties = tool.inputSchema.get('properties', {})
                            print(f"DEBUG: Schema properties: {schema_properties}")

                            for param_name, param_info in schema_properties.items():
                                if not params:  # Check if we have enough parameters
                                    raise ValueError(f"Not enough parameters provided for {func_name}")
                                    
                                value = params.pop(0)  # Get and remove the first parameter
                                param_type = param_info.get('type', 'string')
                                
                                print(f"DEBUG: Converting parameter {param_name} with value {value} to type {param_type}")
                                
                                # Convert the value to the correct type based on the schema
                                if param_type == 'integer':
                                    arguments[param_name] = int(value)
                                elif param_type == 'number':
                                    arguments[param_name] = float(value)
                                elif param_type == 'array':
                                    # Handle array input
                                    if isinstance(value, str):
                                        value = value.strip('[]').split(',')
                                    arguments[param_name] = [int(x.strip()) for x in value]
                                else:
                                    arguments[param_name] = str(value)

                            print(f"   Final arguments: {arguments}")
                            print(f"   Calling MCP tool: {func_name}")
                            
                            result = await session.call_tool(func_name, arguments=arguments)
                            print(f"   Raw result: {result}")
                            
                            # Get the full result content
                            if hasattr(result, 'content'):
                                print(f"   Result has content attribute")
                                # Handle multiple content items
                                if isinstance(result.content, list):
                                    iteration_result = [
                                        item.text if hasattr(item, 'text') else str(item)
                                        for item in result.content
                                    ]
                                else:
                                    iteration_result = str(result.content)
                            else:
                                print(f"   Result has no content attribute")
                                iteration_result = str(result)
                                
                            print(f"   Final result: {iteration_result}")
                            
                            # Format the response based on result type
                            if isinstance(iteration_result, list):
                                result_str = f"[{', '.join(iteration_result)}]"
                            else:
                                result_str = str(iteration_result)
                            
                            iteration_response.append(
                                f"In the {iteration + 1} iteration you called {func_name} with {arguments} parameters, "
                                f"and the function returned {result_str}."
                            )
                            last_response = iteration_result

                        except Exception as e:
                            print(f"DEBUG: Error details: {str(e)}")
                            print(f"DEBUG: Error type: {type(e)}")
                            import traceback
                            traceback.print_exc()
                            iteration_response.append(f"Error in iteration {iteration + 1}: {str(e)}")
                            break

                    elif response_text.startswith("FINAL_ANSWER:"):
                        print("\n=== Agent Execution Complete ===")
                        print("=== PAINT AUTOMATION STARTING ===")
                        
                        # Extract the final calculated result
                        final_result = response_text.replace("FINAL_ANSWER:", "").strip()
                        print(f"Final calculated result: {final_result}")
                        
                        # Get the ASCII values and exponential sum for display
                        ascii_result = None
                        exp_sum = None
                        
                        # Try to get the detailed results from our calculations
                        if last_response:
                            if isinstance(last_response, list):
                                exp_sum = last_response
                            else:
                                exp_sum = last_response
                        
                        # Extract the actual calculated value from the result
                        import json
                        try:
                            # Parse the JSON result to get the actual calculated value
                            print(f"DEBUG: last_response[0] = {last_response[0]}")
                            result_data = json.loads(last_response[0])
                            print(f"DEBUG: Parsed JSON = {result_data}")
                            
                            actual_exponential_sum = result_data.get('exponential_sum', final_result)
                            formatted_sum = result_data.get('formatted_sum', final_result)
                            ascii_values = result_data.get('ascii_values', [73, 78, 68, 73, 65])
                            
                            print(f"DEBUG: actual_exponential_sum = {actual_exponential_sum}")
                            print(f"DEBUG: formatted_sum = {formatted_sum}")
                            print(f"DEBUG: ascii_values = {ascii_values}")
                            
                            # Create text for Paint with only the exponential sum value
                            paint_text = f"{actual_exponential_sum}"
                        except Exception as e:
                            print(f"DEBUG: JSON parsing failed: {e}")
                            # Fallback if JSON parsing fails - use only the final result
                            paint_text = f"{final_result}"
                        
                        print(f"Text to insert in Paint: {paint_text}")
                        
                        # Use the working Paint automation script with actual calculated values
                        print("Running Paint automation with calculated results...")
                        import subprocess
                        import sys
                        
                        # Create a modified version of the Paint script with our calculated text
                        # Escape the text properly for the f-string
                        escaped_text = paint_text.replace('"', '\\"').replace('\n', '\\n')
                        paint_script_content = f'''
import pyautogui
import time
import keyboard
import subprocess
import math

print("CALCULATING EXPONENTIAL SUM FOR 'INDIA'")
# Use the actual calculated results from LLM
paint_text = """{escaped_text}"""
print(f"Text to insert: '{{paint_text}}'")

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
    
    # Type the calculated results
    pyautogui.typewrite(paint_text)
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
    
    # Save File - COMMENTED OUT
    # print("Saving file...")
    # from datetime import datetime
    # 
    # now = datetime.now()
    # timestamp = now.strftime("%m%d%y%H%M")
    # filename = f"my_paint_{{timestamp}}.png"
    # 
    # file_menu_x, file_menu_y = 2356, 25
    # pyautogui.click(file_menu_x, file_menu_y)
    # time.sleep(0.5)
    # pyautogui.hotkey('ctrl', 'shift', 's')
    # time.sleep(1)
    # pyautogui.typewrite(filename)
    # time.sleep(0.5)
    # pyautogui.press('enter')
    # time.sleep(1)
    # print(f"File saved: {{filename}}")
    print("Automation complete!")
    
except Exception as e:
    print(f"Error: {{e}}")

print("Process complete")
'''
                        
                        # Write the script to a temporary file
                        with open('temp_paint_automation.py', 'w') as f:
                            f.write(paint_script_content)
                        
                        # Run the Paint automation script
                        print("Executing Paint automation...")
                        result = subprocess.run([sys.executable, 'temp_paint_automation.py'], 
                                              capture_output=True, text=True)
                        
                        if result.returncode == 0:
                            print("Paint automation completed successfully!")
                            print("Output:", result.stdout)
                        else:
                            print("Paint automation had errors:")
                            print("Error:", result.stderr)
                        
                        # Clean up temporary file
                        import os
                        try:
                            os.remove('temp_paint_automation.py')
                        except:
                            pass
                        
                        print("=== PAINT AUTOMATION COMPLETE ===")
                        # print("File saved with calculated results!")  # COMMENTED OUT - No file saving
                        break

                    iteration += 1

    except Exception as e:
        print(f"Error in main execution: {e}")
        import traceback
        traceback.print_exc()
    finally:
        reset_state()  # Reset at the end of main

if __name__ == "__main__":
    asyncio.run(main())
    
    
