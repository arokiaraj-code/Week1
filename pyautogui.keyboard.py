import from pyautogui
import from time
inport from screenshot
pyautogui.typewrite("hello, World!", interval=0.25)  # Type out the text with a delay of 0.25 seconds between each character
time.sleep(1)  # Wait for 1 second
pyautogui.hotkey("ctrl", "c")  # Press Ctrl+C to copy the selected text
#special keys
pyautogui.press("enter")  # Press the Enter key
#holding key
pyautogui.keyDown("ctrl")  # Hold down the Ctrl key
pyautogui.press("v")  # Press the V key to paste the copied text
pyautogui.keyUp("ctrl")  # Release the Ctrl key
#screenshot
pyautogui.screenshot("screenshot.png")  # Take a screenshot and save it as "screenshot.png"
