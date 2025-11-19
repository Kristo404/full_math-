import time

lyrics = [
    "",
    "",
    "",
    "Do you think I have forgotten?",
    "Do you think I have forgotten?",
    "Do you think I have forgotten about you?",
    "",
    "There was something about you that now I can't remember",
    "It's the same damn thing that made my heart surrender",
    "And I'll miss you on a train",
    "I'll miss you in the morning",
    "I never know what to think about, so think about you"
]

def play_lyrics(lyrics, delay=3):
    for line in lyrics:
        print(line)
        time.sleep(delay)

if __name__ == "__main__":
    print("Playing lyrics:\n")
    play_lyrics(lyrics)
