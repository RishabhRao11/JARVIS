import datetime
import re
import os
import random
import smtplib
import subprocess
import time
import webbrowser
import pyautogui
import pyttsx3
import wikipedia
import speech_recognition as sr
from playsound import playsound
from pyowm.owm import OWM


import a
import birth
import day

engine = pyttsx3.init()

def Click(option, c):
    if option == "left":
        pyautogui.click(button="left", clicks=c)
    if option == "right":
        pyautogui.click(button="right", clicks=c)

def rate(amount):
    engine.setProperty("rate", amount)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def sendEmail(to):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.ehlo()
    f = open("pp.txt", "r")
    data = f.read()
    server.login('rishisrao@gmail.com', data)
    content = takeCommand()
    server.sendmail('rishisrao@gmail.com', to, content)
    server.close()
    f.close()

def sendTextEmail(to,content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.ehlo()
    f = open("pp.txt", "r")
    data = f.read()
    server.login('rishisrao@gmail.com', data)
    server.sendmail('rishisrao@gmail.com', to, content)
    server.close()
    f.close()

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("listening...")
        r.pause_threshold = 0.5
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"You said: {query}\n")

    except Exception:
        print("Say that again please...")
        return "None"
    return query

def remind_dad():
    from datetime import datetime
    import pywhatkit

    now = datetime.now()
    date = now.strftime("%d")
    if date == "01":
        sendTextEmail('sunilprao@yahoo.com', 'payment due for today')
        return 'sent an email to dad'

def wishMe():
    hour = int(datetime.datetime.now().hour)
    rate(180)
    if 0 <= hour < 12:
        speak("Good Morning Sir")
        command = takeCommand().lower()
        if "good morning" in command:
            rate(170)
            speak("Thank you sir")
            speak("Sir today is")
            speak(day.check_day())
            # speak("oh and it is")
            # speak(birth.birth_check())
            # speak(remind_dad())

            rate(180)


    elif 12 <= hour < 13:
        speak("Good Afternoon Sir")
        command = takeCommand().lower()
        if "good afternoon" in command:
            rate(170)
            speak("Thank you sir")
            speak("Sir today is")
            speak(day.check_day())
            # speak("oh and it is")
            # speak(birth.birth_check())
            # speak(remind_dad())

            rate(180)


    else:
        speak("Good Evening Sir")
        command = takeCommand().lower()
        if "good evening" in command:
            rate(170)
            speak("Thank you sir")
            speak("Sir today is")
            speak(day.check_day())
            # speak("oh and it is")
            # speak(birth.birth_check())
            # speak(remind_dad())

            rate(180)

def news():
    import requests
    from bs4 import BeautifulSoup

    head={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'}
    url = "https://news.ycombinator.com/"

    r = requests.get(url, headers=head)
    soup = BeautifulSoup(r.content, "html.parser")
    s = soup.findAll('a', attrs={"class":"storylink"})
    for i in range(0,5):
        try:
            info = s[i].text
            print("\n")
            print(info)
            print("\n")
            speak(info)
        except IndexError as e:
            speak(info)

if __name__ == "__main__":
    wishMe()
    while True:
        query = takeCommand().lower()

        if "open youtube" in query:
            webbrowser.open("https://www.youtube.com/")

        elif "open google" in query:
            webbrowser.open("https://google.com/")

        elif "time" in query:
            strTime = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"Sir, the time is {strTime}")

        elif "calculator" in query:
            speak("opening calculator, sir")
            subprocess.Popen('cmd.exe')
            pyautogui.typewrite('cd C:\\Users\\Admin\\Desktop\\Rishabh\\Python\\Files\\assignment_7')
            pyautogui.press("enter")
            pyautogui.typewrite('python calculator.py')
            pyautogui.press("enter")

        elif "notepad" in query:
            speak("opening notepad, sir")
            subprocess.Popen('cmd.exe')
            pyautogui.typewrite('cd C:\\Users\\Admin\\Desktop\\Rishabh\\Python\\Editors')
            pyautogui.press("enter")
            pyautogui.typewrite('python notepad_editor.py')
            pyautogui.press('enter')

        elif 'python workspace' in query:
            speak('yes sir')
            subprocess.Popen('cmd.exe')
            pyautogui.typewrite('cd C:\\Users\\Admin\\Desktop\\Rishabh\\Python\\Editors')
            pyautogui.press("enter")
            pyautogui.typewrite('python python_compiler.py')
            pyautogui.press('enter')

        elif "sleep" in query:
            rate(180)
            speak("ok sir, i'll meet you next time")
            break

        elif 'passwords' in query:
            command_output = subprocess.run(["netsh", "wlan", "show", "profiles"], capture_output = True).stdout.decode()
            profile_names = (re.findall("All User Profile     : (.*)\r", command_output))
            wifi_list = list()

            if len(profile_names) != 0:
                for name in profile_names:
                    wifi_profile = dict()
                    profile_info = subprocess.run(["netsh", "wlan", "show", "profile", name], capture_output = True).stdout.decode()
                    if re.search("Security key           : Absent", profile_info):
                        continue
                    else:
                        wifi_profile["name"] = name
                        profile_info_pass = subprocess.run(["netsh", "wlan", "show", "profile", name, "key=clear"], capture_output = True).stdout.decode()
                        password = re.search("Key Content            : (.*)\r", profile_info_pass)
                        if password == None:
                            wifi_profile["password"] = None
                        else:
                            wifi_profile["password"] = password[1]

                        wifi_list.append(wifi_profile)

            for x in range(len(wifi_list)):
                print(wifi_list[x])
                time.sleep(2)

            speak('These are the passwords')

        elif "+" in query:
            b = query.split("+")
            num_1 = int(b[0])
            num_2 = int(b[1])
            num_3 = num_1 + num_2
            num_3 = str(num_3)
            speak("Sir, the answer to that is" + num_3)

        elif "-" in query:
            b = query.split("-")
            num_1 = int(b[0])
            num_2 = int(b[1])
            num_3 = num_1 - num_2
            num_3 = str(num_3)
            speak("Sir, the answer to that is" + num_3)

        elif "into" in query:
            b = query.split("into")
            num_1 = int(b[0])
            num_2 = int(b[1])
            num_3 = num_1 * num_2
            num_3 = str(num_3)
            speak("Sir, the answer to that is" + num_3)

        elif "divided by" in query:
            b = query.split("divided by")
            num_1 = int(b[0])
            num_2 = int(b[1])
            num_3 = num_1 / num_2
            num_3 = str(num_3)
            speak("Sir, the answer to that is" + num_3)

        elif "discord" in query:
            speak("Yes sir, right on to it!")
            webbrowser.open("https://discord.com/channels/@me/717602172984098846")

        elif "whatsapp" in query:
            speak("Yes sir")
            webbrowser.open("https://web.whatsapp.com/")

        elif "open gmail" in query:
            speak("Right on it sir")
            webbrowser.open("https://mail.google.com/mail/u/0/?tab=rm&ogbl#inbox")

        elif "cmd" in query:
            speak("Yes sir")
            subprocess.call("cmd.exe")

        elif "thanks" in query:
            rate(180)
            speak("no problem sir")

        elif 'email to sau' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                if "None" in content:
                    speak("What should I say?")
                    content = takeCommand()
                    to = "sauravsrao@gmail.com"
                    sendEmail(to, content)
                    speak("Email has been sent!")
                to = "sauravsrao@gmail.com"
                sendEmail(to, content)
                speak("Email has been sent!")
            except Exception:
                speak("Sorry sir, i am not able to send the mail right now")

        elif "email to dad" in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                if "None" in content:
                    speak("What should I say?")
                    content = takeCommand()
                    to = "sunilprao@yahoo.com"
                    sendEmail(to, content)
                    speak("Email has been sent!")
                to = "sunilprao@yahoo.com"
                sendEmail(to, content)
                speak("Email has been sent!")
            except Exception:
                speak("Sorry sir, i am not able to send the mail right now")

        elif "weather" in query:
            owm = OWM('3f8f2205182e4d6b29b01779714ae5e4')
            mgr = owm.weather_manager()
            weather = mgr.weather_at_place('Bangalore').weather
            temp_dict_celsius = weather.temperature('celsius')
            temp = temp_dict_celsius.get("temp")
            temp_max = temp_dict_celsius.get("temp_max")
            temp = str(temp)
            temp_max = str(temp_max)
            rate(180)
            speak(
                "Sir, the temperature is" + temp + "degrees Celsius. with a maximum of" + temp_max + "degrees "
                                                                                                        "celsius.")


        elif "teams" in query:
            speak("Yes sir")
            subprocess.call("C:\\Users\\Admin\\Desktop\\Rishabh\\Teams_windows_x64.exe")

        elif "introduce" in query:
            a = query.split("yourself to")
            name = a[1]
            rate(130)
            speak(
                f"hey {name} i am Rishabh's personal assistance, and i hope you are having a good day"
            )

        elif "google" in query:
            speak("opening.")
            a = query.split("google")
            a = " ".join(a)
            link = "https://www.google.com/?#q=" + a
            webbrowser.open(link)

        elif "youtube" in query:
            speak("opening.")
            a = query.split("youtube")
            a = " ".join(a)
            webbrowser.open("https://www.youtube.com/results?search_query=" + a)


        elif "play music" in query:
            x = random.randint(0,2)
            music_dir = 'C:\\Users\\Admin\\Desktop\\Rishabh\\Python\\JARVIS\\songs'
            songs = os.listdir(music_dir)
            os.startfile(os.path.join(music_dir, songs[x]))

        elif "slides" in query:
            speak("Yes sir")
            webbrowser.open("https://docs.google.com/presentation/u/0/")

        elif "hangouts" in query:
            speak("Yes sir")
            webbrowser.open("https://hangouts.google.com/")

        elif "sheets" in query:
            speak("Yes sir")
            webbrowser.open("https://docs.google.com/spreadsheets/u/0/")

        elif "docs" in query:
            speak("Yes sir")
            webbrowser.open("https://docs.google.com/document/u/0/")

        elif "meet" in query:
            speak("Yes sir")
            webbrowser.open("https://meet.google.com/")


        elif "type" in query:
            speak("what should i type sir?")
            command = takeCommand()
            if "None" in command:
                speak("what should i type sir?")
                command = takeCommand()
                pyautogui.typewrite(command)
                pyautogui.press("enter")
            pyautogui.typewrite(command)
            pyautogui.press("enter")

        elif "open python" in query:
            speak("Yes sir")
            subprocess.call("C:\\Users\\Admin\\Desktop\\Rishabh\\useless\\VSCodeUserSetup-x64-1.51.1.exe")

        elif "leave" in query:
            pyautogui.moveTo(1748, 111, 2, pyautogui.easeOutQuad)
            pyautogui.click(button="left", clicks=1)

        elif "calendar" in query:
            speak("Yes sir")
            webbrowser.open("https://calendar.google.com/calendar/u/0/r/month/2020/11/1?hl=en")


        elif "8 ball" in query:
            speak("right on to it sir")
            speak("Ok sir, what is your question?")
            b = takeCommand()
            response = [ "It is certain",
                            "It is decidedly so",
                                "Without a doubt",
                                "Yes – definitely",
                                "You may rely on it",
                                "As I see it, yes",
                                "Most likely",
                                "the Outlook is good",
                                "Yes",
                                "Signs point to yes",
                                "Reply hazy, try again",
                                "Ask again later",
                                "Better not tell you now",
                                "Cannot predict now",
                                "Concentrate and ask again",
                                "Don't count on it",
                                "My reply is no",
                                "My sources say no",
                                "Outlook not so good",
                                "Very doubtful",
                                ]

            res = random.choice(response)
            speak(f"sir, your question was {b}, and the answer is, {res}")

        elif "volume up" in query:
            pyautogui.press("volumeup")

        elif "volume down" in query:
            pyautogui.press("volumedown")

        elif "mute" in query and "volume" in query:
            pyautogui.press("volumemute")

        elif "unmute" in query and "volume" in query:
            pyautogui.press("volumemute")

        elif "screenshot" in query:
            x = random.randint(0,100)
            x = str(x)
            screen_shot = pyautogui.screenshot()
            img_str = "image" + x + ".png"
            screen_shot.save('C:\\Users\\Admin\\Pictures\\'+img_str)

        elif "open" in query and "machine" in query:
            speak("Yes sir, right on to it")
            pyautogui.hotkey("ctrl", "win", "d")

        elif "close" in query and "machine" in query:
            speak("Ok sir")
            pyautogui.hotkey("win", "ctrl", "f4")

        elif "close" in query and "tab" in query:
            speak("Ok sir")
            pyautogui.hotkey("ctrl", "w")

        elif "setup" in query and "workspace" in query:
            speak("Right on to it sir.")
            webbrowser.open("https://discord.com/channels/@me/722686677071691878")
            time.sleep(1)
            webbrowser.open("https://www.youtube.com/")
            time.sleep(1)
            speak("Sir, your workspace is ready")


        elif "news" in query:
            rate(165)
            news()

        elif "hai" in query or "hi" in query:
            speak("Hi whats up")

        elif "corona" in query:
            speak(a.covid_cases())

        elif "who is" in query:
            person = query.replace("who is", "")
            info = wikipedia.summary(person, 1)
            rate(160)
            speak(info)
