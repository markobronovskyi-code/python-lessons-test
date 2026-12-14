import pygame

laser_sound = None

try:
    pygame.mixer.init()
except pygame.error:
    pass


def play_laser_sound(sound_path="assets/laser.wav"):
    global laser_sound

    try:
        if laser_sound is None:
            laser_sound = pygame.mixer.Sound(sound_path)
        laser_sound.play()
    except (pygame.error, FileNotFoundError):
        # The game can continue without an audio file.
        return False

    return True