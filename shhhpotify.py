from pycaw.pycaw import AudioUtilities
import pygetwindow

audio_sessions = AudioUtilities.GetAllSessions()
for session in audio_sessions:
    print(session.Process.name())
# windows_titles = pygetwindow.getAllTitles()
# if 'Spotify Free' in windows_titles:
#     print('é anuncio')
#     print(windows_titles)
# else:
#     print('é musica')
#     print(windows_titles)
