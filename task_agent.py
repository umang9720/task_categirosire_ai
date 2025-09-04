import os
from dotenv import load_dotenv
import google.generativeai as genai


# load env
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# List models supported by your API key
# for model in genai.list_models():
#     print(model.name)

# for checking the model supported by your api key
# for m in client.models.list():
#     print(m.id)
# read task from file

def read_task (file_path):
    with open(file_path, 'r') as file:
        task = file.read()
        return task
    
# make a call to openAI with prompt to get the response 
def summarize_tasks(tasks):
    prompt= f"""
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
    # this method is of gpt
    # response = client.chat.completions.create(
    #     model="gpt-4o",
    #     messages=[
    #         {"role": "user", "content": prompt}
    #     ]
    # )
    # return response.choices[0].message.content

    # this method is of gemini:
    model = genai.GenerativeModel("gemini-2.5-pro")
    response = model.generate_content(prompt)
    return response.text

if __name__ == "__main__":
    task_text = read_task("tasks.txt")
    summary = summarize_tasks(task_text)
    print("\n  Task Summary \n")
    print("-" *30)
    print(summary)