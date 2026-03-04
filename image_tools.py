import google.generativeai as genai
import base64

API_KEY = "AIzaSyAFZLWi54UIcNkNiD6T0GzskpyaFj3d1Zo"

genai.configure(api_key = API_KEY)

model = genai.GenerativeModel("gemini-1.5-pro")

response = model.generate_content("Describe a cute cat in detail")

print(response.text)