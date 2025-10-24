# AI-Powered Paint Automation with MCP Integration

## 🎯 Project Overview
This project demonstrates an AI system that combines **LLM decision-making** with **MCP (Model Context Protocol)** tools to automate MS Paint operations. The system shows how AI can:

1. **Convert text to ASCII values** using LLM reasoning
2. **Perform exponential calculations** through MCP tools  
3. **Automate MS Paint** to create visual representations
4. **Show complete LLM decision logs** throughout the process

## 🏗️ System Architecture

### **Perception Layer**
- Extracts facts from user queries like "India calculator ascii"
- Identifies required operations: ASCII conversion + exponential calculations

### **Decision Layer** 
- LLM (Gemini 2.0) plans execution using iterative reasoning
- Makes tool-calling decisions based on available MCP tools
- Shows detailed decision logs for transparency

### **Action Layer**
- MCP tools execute mathematical calculations
- Paint automation creates visual representations
- Files saved with timestamps for documentation

## 📁 Project Structure

```
MyProj_Asgn_4/
├── talk2mcp.py                    # Main LLM client with MCP integration
├── example_mcp_server.py            # MCP server with mathematical tools
├── find_rectangle_with_keyboard.py # Paint automation script
├── main.py                       # Entry point
├── requirements.txt               # Dependencies
├── .env.example                  # Environment variables template
└── README.md                     # This documentation
```

## 🚀 Usage

### **Prerequisites**
```bash
# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Add your GEMINI_API_KEY to .env file
```

### **Running the System**
```bash
# Start the MCP server (in one terminal)
python example_mcp_server.py

# Run the LLM client (in another terminal)  
python talk2mcp.py
```

### **Example Query**
```
Query: "India calculator ascii"
```

**Expected Flow:**
1. LLM extracts facts: Convert "INDIA" to ASCII + exponential calculations
2. MCP tools execute: `strings_to_chars_to_int("INDIA")` → `[73, 78, 68, 73, 65]`
3. MCP tools execute: `int_list_to_exponential_sum([73, 78, 68, 73, 65])`
4. Paint automation: Open Paint → Draw rectangle → Insert result text
5. Save file with timestamp

## 📊 LLM Decision Logging

The system provides comprehensive logging of LLM decision-making:

```
=== LLM DECISION LOG ===
Query: Find the ASCII values of characters in INDIA and then return sum of exponentials of those values.

Iteration 1:
FUNCTION_CALL: strings_to_chars_to_int|INDIA
Result: [73, 78, 68, 73, 65]

Iteration 2:  
FUNCTION_CALL: int_list_to_exponential_sum|[73, 78, 68, 73, 65]
Result: 1.234567e+12

FINAL_ANSWER: [1.234567e+12]

=== PAINT AUTOMATION ===
Opening MS Paint...
Drawing rectangle...
Inserting text: "INDIA ASCII: [73, 78, 68, 73, 65]\nExponential Sum: 1.234567e+12"
Saving file: my_paint_1225241430.png
=== COMPLETE ===
```

## 🛠️ Key Features

- ✅ **LLM-powered decision making** with Gemini 2.0
- ✅ **MCP tool integration** for mathematical operations
- ✅ **Paint automation** with rectangle drawing and text insertion
- ✅ **Comprehensive logging** of AI decision process
- ✅ **File saving** with timestamps
- ✅ **Iterative problem solving** with tool calling

## 🔧 Technical Details

### **MCP Tools Available:**
- `strings_to_chars_to_int(string)` - Convert text to ASCII values
- `int_list_to_exponential_sum(list)` - Calculate exponential sum
- `string_to_exponential_sum(text)` - Complete calculation function
- `open_paint()` - Open MS Paint
- `draw_rectangle(x1, y1, x2, y2)` - Draw rectangle in Paint
- `insert_text(text, x, y, font_size)` - Insert text in Paint
- `save_paint_file()` - Save file with timestamp

### **LLM Integration:**
- Uses Google Gemini 2.0 Flash model
- Implements iterative tool calling
- Provides detailed decision logs
- Handles timeout and error scenarios

## 📈 Assignment Demonstration

This project demonstrates:
1. **AI Perception**: How LLM extracts facts from natural language
2. **AI Decision**: How LLM plans execution using available tools
3. **AI Action**: How MCP tools execute the planned operations
4. **Transparency**: Complete logging of AI decision-making process

## 🤝 Contributing

This is an educational project demonstrating AI-MCP integration for Paint automation.

## 📄 License

Educational use only.

---

**Author**: Raj Harit  
**GitHub**: [@raj-harit-v2](https://github.com/raj-harit-v2)  
**Project**: MyProj_Asgn_4 - AI-Powered Paint Automation
