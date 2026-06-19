import winsound

class Alarm:
    def __init__(self, sound_file="alarm.wav"):
        self.sound_file = sound_file
        self.is_playing = False

    def start(self):
        """Start the alarm."""
        if not self.is_playing:
            self.is_playing = True
            # Play the sound asynchronously and loop it
            winsound.PlaySound(self.sound_file, winsound.SND_FILENAME | winsound.SND_LOOP | winsound.SND_ASYNC)

    def stop(self):
        """Stop the alarm."""
        if self.is_playing:
            self.is_playing = False
            # Stop the currently playing sound
            winsound.PlaySound(None, winsound.SND_PURGE)
