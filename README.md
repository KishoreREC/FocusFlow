# 🎯 FocusFlow

FocusFlow helps you **stay focused** by detecting when your eyes drift away from your work screen.  
If you look away for more than a set time, it alerts you with a sound, shows a popup, and dims your screen to minimize distractions.

---

## 🚀 Features
- Eye tracking using **OpenCV** + **MediaPipe**
- Alerts with **sound + popup**
- Auto dim screen when distracted
- Customizable detection threshold

---

## 🛠 Installation
### 1. Clone the repository

git clone https://github.com/yourusername/FocusFlow.git
cd FocusFlow
Create a virtual environment (optional but recommended)
python -m venv venv


Activate it:

Windows:
venv\Scripts\activate


Mac/Linux:
source venv/bin/activate

Install dependencies
pip install -r requirements.txt

▶ Usage
Place an alert.mp3 file in the project folder (your custom alarm sound).

Run the program:
python main.py


Look at your screen. If you look away for 3 seconds or more, you’ll get:
An alarm sound
A popup warning
A dimmed screen effect

⚙ Configuration
You can adjust the following in main.py:
AWAY_THRESHOLD = 3  # seconds before alert
Change it to your preferred focus detection time.

📌 Requirements
Python 3.8+
Webcam

Libraries: OpenCV, MediaPipe, PyAutoGUI, playsound, screen-brightness-control

DEMO:

![Demo GIF](assets/demo.png)  

📄 License

MIT License – Feel free to modify and use for your personal productivity.


---

## **📜 LICENSE** 

MIT License

Copyright (c) 2025 KishoreREC

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...