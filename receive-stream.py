from time import sleep

import vlc

STREAM_URL = "rtmp://192.168.1.23/live/mystream"

while 1:
    media = vlc.MediaPlayer(STREAM_URL)
    media.play()
    sleep(5)
    while media.is_playing():
        sleep(1)
    media.stop()