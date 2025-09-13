import os
import subprocess
import webbrowser
import platform
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def run_notepad_task():
    system = platform.system()
    if system == "Windows":
        subprocess.Popen(['notepad.exe'])
    elif system == "Darwin":  # macOS
        subprocess.Popen(['open', '-a', 'TextEdit'])
    elif system == "Linux":
        subprocess.Popen(['gedit'])  # or xed, etc.

def open_calculator():
    system = platform.system()
    if system == "Windows":
        subprocess.Popen(['calc.exe'])
    elif system == "Darwin":
        subprocess.Popen(['open', '-a', 'Calculator'])
    elif system == "Linux":
        subprocess.Popen(['gnome-calculator'])  # or qalculate, etc.

def open_webpage(url):
    webbrowser.open(url, new=2)

def open_file_explorer():
    system = platform.system()
    if system == "Windows":
        subprocess.Popen(['explorer'])
    elif system == "Darwin":
        subprocess.Popen(['open', '.'])
    elif system == "Linux":
        subprocess.Popen(['xdg-open', '.'])

def open_command_prompt():
    system = platform.system()
    if system == "Windows":
        subprocess.Popen(['cmd'], creationflags=subprocess.CREATE_NEW_CONSOLE)
    elif system == "Darwin":
        subprocess.Popen(['open', '-a', 'Terminal'])
    elif system == "Linux":
        subprocess.Popen(['gnome-terminal'])  # or xterm, etc.

def open_system_information():
    system = platform.system()
    if system == "Windows":
        subprocess.Popen(['msinfo32'])
    elif system == "Darwin":
        subprocess.Popen(['open', '-a', 'System Information'])
    elif system == "Linux":
        subprocess.Popen(['gnome-system-monitor'])  # or htop, etc.

def restart_computer():
    system = platform.system()
    if system == "Windows":
        subprocess.call(['shutdown', '/r', '/t', '0'])
    elif system == "Darwin":
        subprocess.call(['sudo', 'shutdown', '-r', 'now'])
    elif system == "Linux":
        subprocess.call(['sudo', 'reboot'])

def shutdown_computer():
    system = platform.system()
    if system == "Windows":
        subprocess.call(['shutdown', '/s', '/t', '0'])
    elif system == "Darwin":
        subprocess.call(['sudo', 'shutdown', '-h', 'now'])
    elif system == "Linux":
        subprocess.call(['sudo', 'poweroff'])

