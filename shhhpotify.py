from pycaw.pycaw import AudioUtilities
import pygetwindow
import time
import ctypes
from ctypes import wintypes

audio_sessions = AudioUtilities.GetAllSessions()
for session in audio_sessions:
    if session.Process:
        if session.Process.name() == "Spotify.exe":
            print(session.SimpleAudioVolume.GetMasterVolume())
            currentSession = session.SimpleAudioVolume
            sessionPid = session.Process.pid
while True:
    windows_titles = pygetwindow.getAllWindows()
    for titles in windows_titles:
        pid = wintypes.DWORD()
        ctypes.windll.user32.GetWindowThreadProcessId(titles._hWnd, ctypes.byref(pid))
        print(titles.title, titles._hWnd, pid.value)
        if pid.value == sessionPid:
            if titles.title == "Spotify Free":
                print("musica pausada")
            elif "-" not in titles.title:
                currentSession.SetMasterVolume(0, None)
                print("audio reduzido")
            else:
                currentSession.SetMasterVolume(1.0, None)
                print("audio restaurado")
    time.sleep(1)
