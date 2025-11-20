def birth_check():
    import pywhatkit
    import pyautogui
    from datetime import datetime
    now = datetime.now()
    date = now.strftime("%d %b")

    h = now.strftime("%H")
    m = now.strftime("%M")

    h = int(h)
    m = int(m)

    if date == '15 Apr':
        pywhatkit.sendwhatmsg("+919945505566", "Happy Birthday Avva, hope you have a wonderful year ahead", h, m+1)
        pyautogui.press('enter')
        return "it's Avva's birthday"
    elif date == '25 Mar':
        pywhatkit.sendwhatmsg("+18472242899", "Happy Birthday Doddappa, hope you have a wonderful year ahead", h, m+1)
        pyautogui.press('enter')
        pywhatkit.sendwhatmsg("+919731777077", "Happy Birthday Dad, hope you have a wonderful year ahead", h, m + 1)
        pyautogui.press('enter')
        return "it's Dad's and Doddappa's birthday"
    elif date == '11 Nov':
        pywhatkit.sendwhatmsg("+18476910621", "Happy Birthday Doddamma, hope you have a wonderful year ahead", h, m+1)
        pyautogui.press('enter')
        return "It's doddamma's birthday"
    elif date == '04 Feb':
        pywhatkit.sendwhatmsg("+12242543123", "Happy Birthday Aakash, hope you have a wonderful year ahead", h, m+1)
        pyautogui.press('enter')
        return "It's Aakash's birthday"
    elif date == '28 Apr':
        pywhatkit.sendwhatmsg("+12246192603", "Happy Birthday Samarth, hope you have a wonderful year ahead", h, m+1)
        pyautogui.press('enter')
        return "It's Samarth's birthday"
    elif date == '22 Apr':
        pywhatkit.sendwhatmsg("+919731522022", "Happy Birthday Mom, hope you have a wonderful year ahead", h, m+1)
        pyautogui.press('enter')
        return "It's Mom's birthday"
    elif date == '24 Mar':
        pywhatkit.sendwhatmsg("+919845010636", "Happy Birthday Chickappa, hope you have a wonderful year ahead", h, m+1)
        pyautogui.press('enter')
        return "It's Chickappa's birthday"
    elif date == '11 Apr':
        pywhatkit.sendwhatmsg("+919972385544", "Happy Birthday Chicki, hope you have a wonderful year ahead", h, m+1)
        pyautogui.press('enter')
        return "It's Chicki's birthday"
    elif date == '30 Jul':
        pywhatkit.sendwhatmsg("+919972385544", "Chicki please wish ammu happy birthday from me, Thanks", h, m+1)
        pyautogui.press('enter')
        return "It's Ammu's birthday"
    elif date == '31 Jun':
        pywhatkit.sendwhatmsg("+919980058294", "Happy birthday Mama, hope you have a wonderful year ahead", h, m+1)
        pyautogui.press('enter')
        return "It's Mama's birthday"
    elif date == '19 Jan':
        pywhatkit.sendwhatmsg("+919980524024", "Happy birthday Atha, hope you have a wonderful year ahead", h, m+1)
        pyautogui.press('enter')
        return "It's atha's birthday"
    elif date == '23 Oct':
        pywhatkit.sendwhatmsg("+919663230230", "Happy birthday tulsi, hope you have a wonderful year ahead", h, m+1)
        pyautogui.press('enter')
        return "It's Tulsi's birthday"
    elif date == '04 Mar':
        pywhatkit.sendwhatmsg("+919148286304", "Happy birthday Karan, hope you have a wonderful year ahead", h, m+1)
        pyautogui.press('enter')
        return "It's karan's birthday"
    elif date == '13 Jul':
        pywhatkit.sendwhatmsg("+919901997868", "Happy birthday Shashank, hope you have a wonderful day", h, m+1)
        pyautogui.press('enter')
        return "It's shashanks birthday"
    elif date == '10 Sep':
        pywhatkit.sendwhatmsg("+919108970123", "Happy birthday Bhumi, hope you have a wonderful day", h, m+1)
        pyautogui.press('enter')
        return "It's bhumi birthday"
    else:
        return "looks like nobody's birthday today"

birth_check()