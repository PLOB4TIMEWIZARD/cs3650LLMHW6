import datetime
import json

def get_time(): # returns the current time as a string
    return str(datetime.datetime.now())

def save_notes(notes): # saves notes to a file in JSON format
    with open('notes.json', 'a') as f:
        f.write(notes + "\n")
    return "Note saved successfully."

def read_notes(): # reads notes from a file and returns them as a string
    try:
        with open('notes.json', 'r') as f:
            notes = f.read()
        return notes
    except FileNotFoundError:
        return "No notes found."
    
def calculate(expression): # simple calculator function that evaluates basic math expressions
    try:
        return str(eval(expression))
    except:
        return "Invalid expression."
    
def get_weather(location): # placeholder function for weather API if i want to implement it in the future
    return f"The current weather in {location} is sunny with a temperature of 45°F."