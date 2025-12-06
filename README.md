# JARVIS — Personal Voice-Activated Virtual Assistant  
*A Python-based virtual assistant inspired by Jarvis from Iron Man.*

---

## Overview:  
JARVIS is a personal voice-controlled virtual assistant built using Python.  
It listens to user commands, understands them using speech recognition, and performs automated tasks such as opening applications, fetching Wikipedia summaries, telling the time/date, and more.  

This project was originally developed as an introduction to automation, APIs, and voice interaction systems. It evolved into a full assistant capable of handling 10+ daily tasks.

---

## Features:

- **Voice Activation**  
  Uses the microphone to capture commands via the SpeechRecognition API.

- **AI-Generated Voice Output**  
  JARVIS responds conversationally with text-to-speech.

- **Task & File Automation**  
  Performs operations such as creating files, opening apps, and navigating directories.

- **Wikipedia Integration**  
  Search and summarize topics using the Wikipedia API.

- **Date & Time Reporting**  
  Tells the current time, day, and related info.

- **Extendable Command System**  
  Add custom commands easily by editing the main control loop.

---

## Project Structure:

- jarvis.py # Main program — listens and responds to voice commands
- day.py # Utility functions for time/date handling
- a.py # Additional helper script
- README.md # Project documentation

---

## Tech Stack (APIs)

SpeechRecognition API — interprets voice input

Wikipedia API — retrieves summaries

pyttsx3 / TTS — generates spoken output

Standard libraries (os, datetime, etc.)
