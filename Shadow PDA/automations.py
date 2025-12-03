'''
Python Automation Script File

Glossary of identifiers
------------------------------------------------------------------------------------------------------------------------------

Libraries used in this python file
______________________________________

1. os :- Used to provide a way to interact with the operating system with python scripts.
(Used in open_app,shutdown)

2.win32process :- Used to interact with window processes.
3.win32gui :- Used to control the GUI interface of the windows.
4.win32con :- Provides Windows constants (the “magic numbers” used by Win32 API).
Mainly Used for: Supplying readable names for window actions and messages.
5. psutil :- Used to retireve process and system monitoring library.
(Used in run_app)

6. time :- Used to handle time delays, timestamps and time operations.
(Used in shutdown)

7. webbrowser :- Used to simulate webbrowser actions.
8. urllib.parse :- It is simply the safe, general-purpose method for building URLs 
— especially useful when your code handles any user input or variable text.
(Used in search_'app')

9. pyautogui :- Used to simulate mouse and keyboard actions.
10. dateandtime :- Used to extract the current date and time for the screenshot.
(Used in take_screenshot)

-------------------------------------------------------------------------------------------------------------------------------

Variables used in this python file
_______________________________________

1. apps :- A dictionary to story the process codes of all the apps present in the system.
2. task :- The task to be performed by the script.

3. open_app :- The app to be opened.
4. opened_apps :- List of currently opened apps.

5. pid :- Used to store the process id of running app.
6. process_name :- Name of the active process.
7. window_title :- Title of the active window.
8. hwnd :- Window Handle of the processes.
9. apps :- a temporary variable to store opened_apps.
10. choice :- The choice of app to be selected.
11. action :- The action to be performed on the chosen app.
12. e :- Exceptions stored in form of a variable.

13. query :- The search term to be searched in the apps.
14. search_apps : A dictionary to store the names of apps to be Searched.

15. folder :- A variable to store the folder name.
16. timestamp :- A variable to store current timestamp.
17. path :- The variable to store the path of the screenshots folder.
18. screenshot :- The Variable to store screenshot taken by the script.
-------------------------------------------------------------------------------------------------------------------------------

Functions used in this python file
_________________________________________

1. open_app_fn :- The function to open any application from the apps dict.
2. get_opened_apps :- The function to retrieve the applications which are currently open in the sysytem.
3. show_opened-apps :- The function to display the currently opened applications in the system.
4. switch_to_app :- The funciton to switch to the window of an app opened in the background.
5. close_app :- The function to close any existing app based on the "choice".
6. shutdown :- The function to shutdown the system.
7. search_google :- The function used to search a query in google address.
8. search_youtube :- A function used to search a query in youtube address.
9. search_wiki :- A function used to search a query in wikipedia address.
10. search_app :- Parent function of all search_'app' functions.
11. take_screenhshot :- The function to take screenshots and save it in a folder with current timestamp.

-------------------------------------------------------------------------------------------------------------------------------

'''

import os 

import win32process
import win32gui
import win32con
import psutil

import time

import webbrowser
import urllib.parse

import pyautogui
from datetime import datetime


apps = {("Microsoft Office Word","word", "msword", "winword", "officeword"):"winword",
        ("Visual Studio Code","vscode", "vs","code" ): "code",
        ("Microsoft Office Excel","excel", "msexcel", "spreadsheet","officeexcel"):"excel",
        ("Microsoft Office Powerpoint","powerpoint","mspowerpoint","presentation","presentations","slideshow","officepowerpoint"):"powerpnt",
        ("Notepad","notepad","note","notes"):"notepad",
        ("Calculator","calculator","calc"):"calc",
        ("VLC Player","vlc"):"vlc"}
search_apps = {1:"Google", 2: "Wikipedia", 3:"Youtube"}

#The function to open any apps from the said dictionary
def open_app_fn(open_app):
            for keys, values in apps.items():
                if open_app.strip().lower() in keys:
                    print(f"Opening the {keys[0]}")
                    os.system(f"start {values}")


def get_opened_apps():
                """Return a list of (hwnd, process_name, windows_title) for visible windows."""
                opened_apps = []
                def enum_window_callback(hwnd, _):
                    if win32gui.IsWindowVisible(hwnd) and win32gui.GetWindowText(hwnd):
                        _, pid = win32process.GetWindowThreadProcessId(hwnd)
                        try:
                            process_name = psutil.Process(pid).name()
                            window_title = win32gui.GetWindowText(hwnd)
                            opened_apps.append((hwnd, process_name, window_title))
                        except (psutil.NoSuchProcess, psutil.AccessDenied):
                            pass

                win32gui.EnumWindows(enum_window_callback, None)
                return opened_apps

def show_opened_apps():
                print("\n📂 Opened Applications:\n" + "-"*60)
                apps = get_opened_apps()
                for i, (_, name,title) in enumerate(apps,start=0):
                    print(f"{i:2d}. {name:25} | {title}")
                return apps

def switch_to_app(hwnd):
    """Bring window to the foreground."""
    try:
          win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
          win32gui.SetForegroundWindow(hwnd)
          print("Switched to the desired app successfully")
    except Exception as e:
          print(f"Failed to switch window: {e}")

def close_app(hwnd):
      try:
            win32gui.PostMessage(hwnd,win32con.WM_CLOSE,0,0)
            print("Closed app successfully")
      except Exception as e:
            print(f"Application couldn't be closed : {e}")

def run_app(): 
    while True:
                apps = show_opened_apps()
                try:
                    choice = int(input("Enter the number of the app you want to control:-"))
                    if choice not in apps:
                        print("Invalid choice input")
                        continue
                except ValueError:
                      print("Please enter a valid number")
                      continue
                      
                hwnd, process_name, title = apps[choice]
                print("Enter the action you want to perform on these apps :- ")
                action = input("'s' for switch and 'c' for close and 'e' to exit this task :- ")

                if action[0].strip().lower() == 's':
                    switch_to_app(hwnd)
                elif action[0].strip().lower() == 'c':
                    close_app(hwnd)
                elif action[0].strip().lower() == 'e':
                      break
                else:
                    print("Invalid choice. Please type 's' or 'c' or 'e'")

def shutdown():
    print("Shuting down your system")
    print("Good-Bye Sir")
    time.sleep(5)
    os.system("shutdown /s /t 0")

def search_youtube(query):
    url = url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(query)
    webbrowser.open(url)

def search_wiki(query):
    url = "https://en.wikipedia.org/wiki/" + urllib.parse.quote(query)
    webbrowser.open(url)

def search_google(query):
    url = "https://www.google.com/search?q=" + urllib.parse.quote(query)
    webbrowser.open(url)

def search_app():
      while True:
                try:
                    print("1.For Google \n2.For Wikipedia\n3.For Youtube\n4.Exit")
                    choice = int(input("Enter the app you want to search in :-"))
                    if choice not in (1,2,3):
                        print("\nPlease enter valid choice\n")
                        continue
                except ValueError:
                    print("\nPlease Enter a valid choice from 1-3\n")
                    continue
                      
                query = input(f"Enter what you wanna search in {search_apps[choice]} :-v")
                if choice == 1:
                    print(f"\nSearching '{query}' in search_apps[choice]\n")
                    search_google(query)
                if choice == 2:
                    print(f"\nSearching '{query}' in search_apps[choice]\n")
                    search_wiki(query)
                if choice == 3:
                    print(f"\nSearching '{query}' in search_apps[choice]\n")
                    search_youtube(query)
                if choice == 4:
                    break

def take_screenshot():
     folder = "screenshots"
     os.makedirs(folder,exist_ok=True)

     timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
     file_name = f"Screenshot_{timestamp}.png"

     path = os.path.join(folder,file_name)
     
     screenshot = pyautogui.screenshot()
     screenshot.save(path)

     print(f"Screenshot successfully taken and stored in screenshots folder as\n'{file_name}'")

while True:
    task = input("Enter the task to be performed:- ")

    match task:
        case "open":
            open_app = input("Enter the app to be opened:- ")
            open_app_fn(open_app)    
        case "close":  
            run_app()
        case "shutdown":
            shutdown()
        case "search":
            search_app()
        case "screenshot":
            take_screenshot()    
        case "end":
            break;

    



