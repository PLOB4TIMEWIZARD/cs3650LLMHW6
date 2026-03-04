from google.genai import Client
import json
import os
import base64


API_KEY = "AIzaSyAFZLWi54UIcNkNiD6T0GzskpyaFj3d1Zo"
NOTES_FILE = "notes.json"

client = Client(api_key = API_KEY)


if os.path.exists(NOTES_FILE):
    with open(NOTES_FILE, "r") as f:
        notes = json.load(f)
else:
    notes = []

def save_note(title, content):
    note = {"title": title, "content": content}
    notes.append(note)
    with open(NOTES_FILE, "w") as f:
        json.dump(notes, f, indent=2)
    print("Note saved!")

def list_notes():
    if not notes:
        print("No notes yet.")
        return
    for i, note in enumerate(notes, 1):
        print(f"{i}. {note['title']}: {note['content']}")

def generate_image(prompt):
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash-image",
            contents=prompt
        )

        
        for part in response.candidates[0].content.parts:
            if part.inline_data:
                image_bytes = base64.b64decode(part.inline_data.data)

                with open("generated_image.png", "wb") as f:
                    f.write(image_bytes)

                print("Image saved as generated_image.png")
                return

        print("No image returned.")

    except Exception as e:
        print("Error generating image:", e)



def chat_with_ai(user_message):
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_message
        )

        print("AI:", response.text)

    except Exception as e:
        print("Error chatting with AI:", e)


print("Terminal AI Assistant")
print("Commands: note, list, chat, image, exit")



while True:
    cmd = input(">> ").strip().lower()

    if cmd == "exit":
        print("Goodbye!")
        break

    elif cmd == "note":
        title = input("Note title: ")
        content = input("Note content: ")
        save_note(title, content)

    elif cmd == "list":
        list_notes()

    elif cmd == "chat":
        user_message = input("You: ")
        chat_with_ai(user_message)

    elif cmd == "image":
        prompt = input("Image prompt: ")
        generate_image(prompt)

    else:
        print("Unknown command. Try: note, list, chat, image, exit")