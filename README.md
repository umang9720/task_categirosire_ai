# 🎯 Smart Task Prioritizer

A simple yet powerful Python tool that uses Google's Gemini AI to automatically categorize your tasks into priority levels. Perfect for staying organized and focused on what matters most!

## 🌟 What Does This Tool Do?

This tool reads your tasks from a text file and uses AI to sort them into three categories:
- **High Priority**: Urgent tasks with deadlines
- **Medium Priority**: Important tasks without strict deadlines  
- **Low Priority**: Tasks that can wait

## 📋 Prerequisites

Before you start, make sure you have:
- Python 3.7 or higher installed
- A Google AI Studio account (free!)
- Basic knowledge of running Python scripts

## 🚀 Installation

1. **Clone or download this project**
2. **Install required packages:**
   ```bash
   pip install google-generativeai python-dotenv
   ```
3. **Get your Gemini API key:**
   - Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a new API key (it's free!)
   - Copy the key

4. **Create a `.env` file** in your project folder:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

## 📄 Code Explanation (Line by Line)

Let's break down what each part of the code does:

### Imports and Setup
```python
import os
from dotenv import load_dotenv
import google.generativeai as genai
```
- `os`: Helps us work with operating system features
- `dotenv`: Loads secret keys from a `.env` file (keeps your API key safe!)
- `google.generativeai`: The magic AI library from Google

### Loading Your Secret Key
```python
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
```
- Loads your API key from the `.env` file
- Tells Gemini AI to use your key for authentication

### Reading Tasks Function
```python
def read_task(file_path):
    with open(file_path, 'r') as file:
        task = file.read()
        return task
```
- Opens your `tasks.txt` file
- Reads all the text inside
- Returns it as a string

### The AI Magic Function
```python
def summarize_tasks(tasks):
    prompt = f"""
    You are a smart planning agent:
    Given a list of tasks, categorize them into 3 priority buckets:
    - High Priority: Tasks that are urgent and have a deadline
    - Medium Priority: Tasks that are important but do not have a deadline
    - Low Priority: Tasks that are not important and do not have a deadline
    Tasks:
    {tasks}
    Return the Response in this format:
    High Priority:
    - task 1
    - task 2
    Medium Priority:
    - task 1
    - task 2
    Low Priority:
    ...
    """
    model = genai.GenerativeModel("gemini-2.5-pro")
    response = model.generate_content(prompt)
    return response.text
```
- Creates a detailed instruction for the AI
- Tells the AI exactly how to categorize tasks
- Uses Gemini 2.5 Pro model (the smart one!)
- Returns the AI's organized response

### Running Everything
```python
if __name__ == "__main__":
    task_text = read_task("tasks.txt")
    summary = summarize_tasks(task_text)
    print("\n  Task Summary \n")
    print("-" * 30)
    print(summary)
```
- Reads tasks from your file
- Sends them to AI for organization
- Prints the beautiful results!

## 📝 How to Use

1. **Create a `tasks.txt` file** with your tasks:
   ```
   Buy groceries for the party tomorrow
   Learn Python programming
   Call mom
   Finish project report due Friday
   Watch Netflix
   ```

2. **Run the script:**
   ```bash
   python task_prioritizer.py
   ```

3. **See your organized tasks!**

## 🎉 New Fun Features to Add

### 1. Save Output to File
Add this function to save results:

```python
def save_to_file(content, filename):
    with open(filename, 'w') as file:
        file.write(content)
    print(f"✅ Results saved to {filename}")
```

### 2. Multiple Output Formats
```python
def save_as_markdown(content):
    # Save with better formatting
    with open("prioritized_tasks.md", 'w') as file:
        file.write("# 📋 My Prioritized Tasks\n\n")
        file.write(content)

def save_as_json(tasks_dict):
    import json
    with open("tasks.json", 'w') as file:
        json.dump(tasks_dict, file, indent=2)
```

### 3. Add Colors to Terminal Output
```python
def print_colored_results(summary):
    lines = summary.split('\n')
    for line in lines:
        if 'High Priority' in line:
            print(f"\033[91m{line}\033[0m")  # Red
        elif 'Medium Priority' in line:
            print(f"\033[93m{line}\033[0m")  # Yellow
        elif 'Low Priority' in line:
            print(f"\033[92m{line}\033[0m")  # Green
        else:
            print(line)
```

### 4. Task Statistics
```python
def get_task_stats(summary):
    high_count = summary.count('High Priority:') + summary.count('- ') // 3
    # Add logic to count tasks in each category
    print(f"📊 Task Statistics:")
    print(f"🔴 High Priority: {high_count} tasks")
    print(f"🟡 Medium Priority: {medium_count} tasks") 
    print(f"🟢 Low Priority: {low_count} tasks")
```

### 5. Interactive Mode
```python
def interactive_mode():
    print("🎯 Interactive Task Prioritizer")
    tasks = []
    while True:
        task = input("Enter a task (or 'done' to finish): ")
        if task.lower() == 'done':
            break
        tasks.append(task)
    return '\n'.join(tasks)
```

### 6. Email Integration
```python
import smtplib
from email.mime.text import MIMEText

def email_results(summary, recipient):
    # Send prioritized tasks via email
    # (Add your email configuration)
    pass
```

## 🛠️ Enhanced Version

Here's an upgraded version with multiple features:

```python
import os
import json
from datetime import datetime
from dotenv import load_dotenv
import google.generativeai as genai

class TaskPrioritizer:
    def __init__(self):
        load_dotenv()
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        self.model = genai.GenerativeModel("gemini-2.5-pro")
    
    def prioritize_and_save(self, tasks, save_format='txt'):
        summary = self.summarize_tasks(tasks)
        
        # Save in multiple formats
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if save_format == 'txt':
            filename = f"prioritized_tasks_{timestamp}.txt"
            with open(filename, 'w') as f:
                f.write(summary)
        elif save_format == 'md':
            filename = f"prioritized_tasks_{timestamp}.md"
            with open(filename, 'w') as f:
                f.write("# 📋 Prioritized Tasks\n\n")
                f.write(summary)
        
        print(f"✅ Tasks saved to {filename}")
        return summary
```

## 🎨 Customization Ideas

1. **Different AI Models**: Try `gemini-1.5-pro` for different results
2. **Custom Categories**: Modify the prompt for work/personal categories
3. **Due Date Detection**: Enhance AI to detect and sort by dates
4. **Priority Scores**: Ask AI to give numerical priority scores
5. **Task Dependencies**: Identify which tasks depend on others

## 🔍 Troubleshooting

**API Key Issues:**
- Make sure your `.env` file is in the same folder as your script
- Check that your API key is valid in Google AI Studio

**File Not Found:**
- Ensure `tasks.txt` exists in the same folder
- Check file permissions

**Import Errors:**
- Run `pip install -r requirements.txt` if you create one
- Make sure Python version is compatible

## 📚 What You'll Learn

By using and modifying this code, you'll learn about:
- Working with APIs
- File handling in Python
- Environment variables and security
- AI prompt engineering
- Code organization and functions

## 🌈 Make It Your Own!

This is just the beginning! You can:
- Add a web interface with Flask
- Create a mobile app
- Integrate with calendar apps
- Add voice input/output
- Build a task tracking dashboard

## 📞 Support

If you run into issues:
1. Check the troubleshooting section
2. Make sure all dependencies are installed
3. Verify your API key is working
4. Try with simpler tasks first

---

**Happy Task Organizing! 🎯✨**

*Remember: The best productivity tool is the one you actually use. Start simple and add features as you need them!*