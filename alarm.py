import datetime
import time
import os
import sys

# Import the mixer module from pygame for sound functionality.
# If you don't have pygame installed, open your terminal and run:
# pip install pygame
try:
    import pygame
    from pygame import mixer
    pygame.init()
    mixer.init()
except ImportError:
    print("Pygame is not installed. Please install it using 'pip install pygame'")
    sys.exit()

def get_valid_time_input():
    """
    Prompts the user for a time and validates the format.
    Returns a datetime.time object.
    """
    while True:
        try:
            alarm_time_str = input("Enter alarm time in HH:MM:SS format (e.g., 07:30:00): ")
            alarm_time = datetime.datetime.strptime(alarm_time_str, "%H:%M:%S").time()
            return alarm_time
        except ValueError:
            print("Invalid time format. Please use HH:MM:SS.")

def get_valid_file_path():
    """
    Prompts the user for a sound file path and validates if it exists.
    Returns the valid file path.
    """
    while True:
        file_path = input("Enter the path to your alarm tone file (e.g., 'C:/sounds/alarm.mp3'): ")
        if os.path.exists(file_path):
            return file_path
        else:
            print("File not found. Please enter a valid path.")

def get_valid_snooze_duration():
    """
    Prompts the user for a snooze duration in seconds and validates it.
    Returns the snooze duration.
    """
    while True:
        try:
            snooze_str = input("Enter snooze duration in seconds (e.g., 300 for 5 minutes): ")
            snooze_duration = int(snooze_str)
            if snooze_duration > 0:
                return snooze_duration
            else:
                print("Snooze duration must be a positive number.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def set_alarm():
    """
    Main function to set and run the alarm.
    """
    print("--- Alarm Clock ---")
    alarm_time = get_valid_time_input()
    tone_file = get_valid_file_path()
    snooze_duration = get_valid_snooze_duration()

    # Load the alarm sound
    try:
        mixer.music.load(tone_file)
    except pygame.error:
        print("Error loading sound file. Please ensure it's a valid format (.mp3, .wav, etc.).")
        return

    print(f"Alarm set for {alarm_time.strftime('%H:%M:%S')}")
    print("Waiting for the alarm...")

    # Main loop to check the current time
    while True:
        current_time = datetime.datetime.now().time()

        # Check if the current time matches the alarm time
        if current_time >= alarm_time:
            print("\n!!! Wake Up !!!")
            mixer.music.play(-1)  # Play the music on a loop

            # Wait for user input
            while True:
                action = input("Type 'stop' to turn off the alarm or 'snooze' to snooze: ").lower()
                if action == 'stop':
                    mixer.music.stop()
                    print("Alarm stopped. Have a good day!")
                    return
                elif action == 'snooze':
                    mixer.music.stop()
                    print(f"Snoozing for {snooze_duration} seconds...")
                    # Calculate the new alarm time for snoozing
                    snooze_end_time = datetime.datetime.now() + datetime.timedelta(seconds=snooze_duration)
                    alarm_time = snooze_end_time.time()
                    print(f"Alarm snoozed. New alarm time is {alarm_time.strftime('%H:%M:%S')}")
                    break  # Exit the inner loop to continue the main loop
                else:
                    print("Invalid option. Please type 'stop' or 'snooze'.")
        
        # Pause the loop to avoid high CPU usage
        time.sleep(1)

if __name__ == "__main__":
    set_alarm()

