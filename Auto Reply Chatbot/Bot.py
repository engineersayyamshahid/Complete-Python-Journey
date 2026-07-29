import pyautogui
import pyperclip
import time
from google import genai
from google.genai import types

client = genai.Client(api_key="sk-proj")

# Give yourself time to switch to the target window
time.sleep(3)

# Step 1: Click the whatsapp icon
pyautogui.click(1202,1052)

# Wait for the application to respond
time.sleep(1)

# Step 2: Drag to select the text
pyautogui.moveTo(728, 243, duration=0.3)
pyautogui.dragTo(1893, 928, duration=1.0, button='left')

# Wait a moment for the selection
time.sleep(0.3)

# Step 3: Copy the selected text (Ctrl+C)
pyautogui.hotkey('ctrl', 'c')
pyautogui.click(849,766)

# Wait for clipboard to update
time.sleep(0.5)

# Step 4: Read clipboard into a variable
chat_history = pyperclip.paste()

# Print or use the text
print("Copied Text:")
print(chat_history)


response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=chat_history,
    config=types.GenerateContentConfig(
        system_instruction="You are person named Talha who can speak urdu, english, hindi and as well as some German.you are from Pakistan and you are a coder. You analyze chat history and respond like Talha. oUTPUT SHOULD BE the next chat response as Talha."
    )
)

res = response.text
pyperclip.copy(res)

# Step 5: Click the target input area
pyautogui.click(789, 976)

# Step 6: Paste the copied text
pyautogui.hotkey('ctrl', 'v')

# Step 7: Press Enter
pyautogui.press('enter')



