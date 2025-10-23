
import os
import subprocess
import sys  # Add this line
os.system("cls")
os.system("pip install opencv-python colorama pystyle pynput imutils")

import cv2
import imutils
import numpy as np  # Add this line
import time
from pystyle import *
from colorama import Fore, Style
from pynput.keyboard import Controller, Key
os.system("cls")

def countdown_timer(seconds):
    for i in range(seconds, 0, -1):
        print(f"Motion detection will start in {i} seconds...")
        time.sleep(1)

def detect_person_movement(video_source, method_choice):
    video_stream = cv2.VideoCapture(video_source)
    bg_subtractor = cv2.createBackgroundSubtractorMOG2(history=100, varThreshold=25, detectShadows=False)
    time.sleep(2)
    delay_passed = False
    k = Controller()

    while True:
        ret, frame = video_stream.read()
        if not ret:
            break

        frame = imutils.resize(frame, width=500)
        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        fg_mask = bg_subtractor.apply(gray_frame)

        fg_mask = cv2.erode(fg_mask, None, iterations=2)
        fg_mask = cv2.dilate(fg_mask, None, iterations=2)

        contours = cv2.findContours(fg_mask.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        contours = imutils.grab_contours(contours)
        total_area = frame.shape[0] * frame.shape[1]

        for contour in contours:
            contour_area = cv2.contourArea(contour)
            if 1000 < contour_area < 0.1 * total_area:
                (x, y, w, h) = cv2.boundingRect(contour)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (128, 128, 128), -1)
                if method_choice == "1" and delay_passed:
                    print("MOTION DETECTED!")
                elif method_choice == "2":
                    k.type("ALERT!")
                    k.press(Key.enter)
                    k.release(Key.enter)
                    k.press(Key.ctrl)
                    k.press("t")
                    k.release(Key.ctrl)
                    k.release("t")
                    k.release(Key.enter)
                    exit()  # Release the 'ENTER' key


        cv2.imshow("Person Movement Detector", frame)

        if not delay_passed:
            delay_passed = True

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    video_stream.release()
    cv2.destroyAllWindows()

def get_ip_address():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip_address = s.getsockname()[0]
        s.close()
        return ip_address
    except Exception as e:
        return None

def get_computer_name():
    try:
        computer_name = socket.gethostname()
        return computer_name
    except Exception as e:
        return None

def detect_person_movement_from_sources_2(camera_sources, k):
    video_streams = [cv2.VideoCapture(source) for source in camera_sources]

    prev_frames = [None] * len(camera_sources)
    delay_passed = [False] * len(camera_sources)

    while True:
        for i, video_stream in enumerate(video_streams):
            ret, frame = video_stream.read()

            if not ret:
                continue

            frame = imutils.resize(frame, width=500)
            gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

            if prev_frames[i] is None:
                prev_frames[i] = gray_frame
                continue

            frame_diff = cv2.absdiff(prev_frames[i], gray_frame)
            thresh = cv2.threshold(frame_diff, 30, 255, cv2.THRESH_BINARY)[1]
            thresh = cv2.dilate(thresh, None, iterations=2)

            contours = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            contours = imutils.grab_contours(contours)

            for contour in contours:
                if cv2.contourArea(contour) > 7000:
                    (x, y, w, h) = cv2.boundingRect(contour)
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (128, 128, 128), -1)

                    print(f"Motion detected in Camera {i + 1}")

                    if not delay_passed[i]:
                        delay_passed[i] = True
                        print(f"Delay passed for Camera {i + 1}")

                    k.type(f"Motion Detected in Camera {i + 1}")
                    k.press(Key.enter)
                    k.release(Key.enter)
                    k.press(Key.ctrl)
                    k.press("t")
                    k.release(Key.ctrl)
                    k.release("t")

            cv2.imshow(f"Camera {i+1} - Person Movement Detector", frame)
            prev_frames[i] = gray_frame.copy()

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    for video_stream in video_streams:
        video_stream.release()
    cv2.destroyAllWindows()

def banner():
        print(Fore.RED + """
    
                                                                                                                                        ⠀⠀⠀⢀⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
                                                                                                          ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡄⢹⠀⠀⡀⠀⠀⠀⠀⠀⠀⣇⠀⠀⠀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
                                                                                                          ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣤⣤⠴⣶⣶⣺⣿⣼⣄⠀⣟⣇⠀⢠⠀⠀⠀⣿⠀⠀⠀⡿⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
                                                                                                        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠀⢀⣤⡿⠚⣹⣧⣶⠟⣏⢛⢹⣿⣿⢉⠉⡏⡿⣿⢻⠶⣤⣰⣷⡇⠠⣰⣿⣇⢀⠆⠀⠀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
                                                                                                        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠇⠀⣸⡟⡋⢸⡆⢰⣿⣷⣄⣸⣏⣏⣹⣿⣿⡄⣸⣷⣿⣇⡟⢀⣴⣿⡟⡿⢶⣿⡟⣿⣮⣀⣠⣞⠁⠀⠀⠀⢀⣰⠃⠀⠀⠀⠀⠀⠀⠀
                                                                                                        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⡀⠀⠀⠀⣿⣠⣞⣽⣿⡿⢿⣷⣄⣿⣟⣧⣽⣿⣟⣿⣿⣿⣟⣿⣿⣿⣿⣿⣿⣿⣿⣻⣿⠟⣼⣿⣿⣷⡟⠿⢧⣄⡀⠀⢠⣿⠃⠀⠀⠀⠀⠀⠀⠀⠀
                                                                                                        ⠀⠀⠀⠀⠀⠀⠀⢀⠀⢱⡄⠀⣄⣿⣿⡉⠁⢻⣿⣥⡽⢿⣻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣿⣿⣿⣿⣯⣿⣿⣯⣿⣿⣿⡿⡻⠿⣶⡾⠋⢉⣶⡿⠥⠄⣠⠞⠀⣀⠀⠀⠀⠀
                                                                                                        ⠀⠀⠀⠀⠀⠀⢠⠸⣆⠀⢹⣭⣿⣅⠘⣿⣾⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣾⣻⡯⣪⣥⡶⠛⣻⣶⣿⢏⠀⣠⣟⡁⢠⠀⢈⡀⠀⢀⠀
                                                                                                        ⠀⠀⠀⠀⠀⠀⣼⠀⠘⣶⣾⠏⣿⣿⢿⣿⣿⣿⣿⡿⠟⢉⣽⣿⣿⣿⠿⠛⠉⠉⠁⠀⠀⠈⠉⠉⠛⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣾⣿⣿⣿⣷⣟⣩⣏⣹⠿⠁⣰⠃⢀⡜⠀
     $$$$$$\  $$$$$$$\   $$$$$$\  $$$$$$$$\ $$$$$$$\  $$\    $$\ $$$$$$$$\ $$$$$$$\                    ⠀⠀⠀⠀⠀⠀⢻⣥⡴⢋⣹⣿⣿⣽⣿⣿⣿⡿⠏⠀⣠⣿⣿⡿⠋⠀⠀⠀⠀⣀⣀⣤⣤⣄⣀⠀⠀⠀⠀⠈⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣟⣿⣶⡾⣷⣶⣾⡟⢉⣾⡇⠀
    $$  __$$\ $$  __$$\ $$  __$$\ $$  _____|$$  __$$\ $$ |   $$ |$$  _____|$$  __$$\                    ⠀⠀⠀⠀⠰⠂⣠⡿⣷⣾⣿⣷⣿⣿⣿⣿⠃⠀⠀⢰⣿⣿⠋⠀⠀⠀⢀⣶⣿⣿⣿⠿⠿⣿⣿⣿⣷⣄⠀⠀⠀⠈⢿⣿⣿⣻⢿⣿⣿⣿⣿⣤⣤⣾⣟⣻⣿⣿⣏⣴⡿⢋⣴⠛
    $$ /  $$ |$$ |  $$ |$$ /  \__|$$ |      $$ |  $$ |$$ |   $$ |$$ |      $$ |  $$ |                    ⠀⠀⠀⠀⣺⣏⣾⠟⣻⣿⣿⠇⣿⣿⡇⠀⠀⢀⣿⣿⡏⠀⠀⠀⢰⣿⣿⠟⠉⠀⠀R ⠉⠻⣿⣿⣷⡀⠀⠀⠀⢻⣿⣿⢣⡙⢿⣿⣿⣿⣿⣯⣿⣶⣾⡿⣟⣭⣶⡾⠋⠀
    $$ |  $$ |$$$$$$$\ |\$$$$$$\  $$$$$\    $$$$$$$  |\$$\  $$  |$$$$$\    $$$$$$$  |                   ⠀⠠⢤⡆⣴⣳⣿⢿⣿⡿⠟⠁⠀⣿⣿⠁⠀⠀⠸⣿⣿⡇⠀⠀⠀⢸⣿⣿⣤⣤⣴⣶⣦⡀⠀⠀⠈⢿⣿⣷⠀⠀⠀⠘⣿⣿⡆⢻⠠⠟⠿⣿⣿⣿⣿⣟⡛⣻⣿⠟⠋⣀⢀⠀
    $$ |  $$ |$$  __$$\  \____$$\ $$  __|   $$  __$$<  \$$\$$  / $$  __|   $$  __$$<                    ⠀⠀⠀⣙⣿⣿⣿⣿⠋⣴⡄⠀⠀⣿⣿⡆⠀⠀⠀⢻⣿⣷⡀⠀⠀⠈⠻⠿⠿⠟⠛⣿⣿⣧ Y⠀⢸⣿⣿⡄⠀⠀⠀⣿⣿⣇⡟⠀⠀⠀⢲⣿⣿⣿⣿⣿⣿⣶⣶⣾⡿⠟⠀
    $$ |  $$ |$$ |  $$ |$$\   $$ |$$ |      $$ |  $$ |  \$$$  /  $$ |      $$ |  $$ |                   ⠀⣀⣠⣿⣟⣷⡿⢁⡾⢸⡁⠀⠀⢻⣿⣷⡀⠀⠀⠈⢿⣿⣿⣤⣀⠀⠀⠀⠀⢀⣰⣿⣿⡏⠀⠀⠀⢸⣿⣿⠁⠀⠀⢠⣿⣿⡟⠀⠀⠀⢠⣿⢿⣢⡻⢿⠙⢿⣛⣏⠁⠀⠀⠀
     $$$$$$  |$$$$$$$  |\$$$$$$  |$$$$$$$$\ $$ |  $$ |   \$  /   $$$$$$$$\ $$ |  $$ |                   ⢠⣾⣿⠟⣽⡟⡇⠙⢿⢄⣇⠀⠀⠀⢿⣿⣷⡄⠀⠀⠀⠙⠿⣿⣿⣿⣷⣶⣿⣿⣿⡿⠋⠀O⠀⣠⣿⣿⡟⠀⠀⠀⣾⣿⠋⠀⠀⢀⢀⣿⡿⢷⣾⣿⣯⣄⣹⡿⠋⠀⠀⠀⠀
     \______/ \_______/  \______/ \________|\__|  \__|    \_/    \________|\__|  \__|                   ⠀⠉⠁⢰⣿⠁⣳⡅⠈⣦⡝⣤⡀⠀⠈⠻⣿⣿⣦⡀⠀⠀N ⠈⠉⠛⠛⠛⠛⠋ J⠀⠀⢀⣴⣿⣿⠟⠀⠀⢀⣾⠟⠁⠀⠀⢠⣬⣿⣿⣿⣞⠇⢳⡌⢿⣿⠁⠀⠀⠀⠀⠀
                                                                                                        ⠀⠀⠀⡿⢧⡀⠉⣩⣤⣧⣈⠙⠺⠶⣤⣄⡈⠻⣿⣿⣷⣦⣤⣀⡀⠀⠀I⠀⠀⣀⣠⣴⣾⣿⣿⠟⠁⠀⢀⣴⠟⠁⠀⢀⣤⣾⣿⣿⠿⣾⠷⣿⣆⡼⠓⣾⡇⠀⠀⠀⠀⠀⠀
                                                                                                        ⠀⠀⠀⠹⢦⣉⣉⣀⠤⡜⠉⠛⢶⣤⣄⣀⣉⡉⠛⠻⠿⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⠋⠁⣠⠴⠞⣉⣀⣀⣤⣶⢶⣻⣿⡵⣘⠢⠈⣦⠘⢿⠇⢰⡿⠁⠀⠀⠀⠀⠀⠀
                                                                                                        ⠀⠀⠀⠀⠀⠙⠛⠛⠛⢧⣤⡴⠋⠀⠈⢻⡿⠾⢿⣷⣶⣤⣴⣆⣌⣭⣉⣩⣭⣉⠀⣄⡤⣄⢠⣤⣄⣠⣴⠾⣿⡿⣏⠘⠻⣧⡘⣿⡜⠶⠄⠈⢤⠞⢠⣿⠃⠀⠀⠀⠀⠀⠀⠀
                                                                                                        ⠀⠀⠀⠀⠀⠀⣯⣭⣽⣳⢦⣉⠲⢤⣠⠏⠀⠀⡼⣱⠋⢹⣿⢻⠟⠛⡟⣿⠟⢻⠟⣟⢿⠻⣟⠛⢯⢻⣯⣆⠘⣿⡌⢳⣄⢻⣷⠈⠀⠀⢀⡤⠋⢠⡾⠃⠀⠀⠀⠀⠀⠀⠀⠀
                                                                                                        ⠀⠀⠀⠀⠀⠘⠿⠉⠉⠻⢷⣌⠙⠲⣽⡃⠀⠀⢷⠇⠀⠸⠁⡞⠀⡀⠙⡟⠂⠀⡟⢿⣼⠀⠹⡇⠈⢧⣎⢿⣇⠸⠿⠀⠉⢮⠏⠃⢀⡴⠊⠀⣠⠟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀
                                                                                                        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠻⢦⡀⠉⠓⢦⣞⠀⠀⠀⠀⠁⠀⠀⠀⡇⠈⠳⡷⠀⡿⠴⠀⠘⠀⠸⠋⠻⣿⠀⠀⠁⠈⢈⡧⠞⠁⠀⠀⠜⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
                                                                                                        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠁⠀⠀⠀⠉⠓⠦⣄⣀⠀⠀⠀⠁⠀⠀⠛⠀⠀⠀⠀⠀⠀⠀⠀⠀⡿⠀⠀⠀⠈⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
                                                                                                        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⠓⠲⠤⢤⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
                                                                                                        ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠉⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀

                                                                                 
                                                                              
    """)
def main():
    os.system("color 4")
    os.system("cls")
    banner()
    # Get IP address and computer name
    ip = get_ip_address()
    computer_name = get_computer_name()

    # Connecting animation
    animation = [Fore.RED + "[■□□□□□□□□□]", "[■■□□□□□□□□]", "[■■■□□□□□□□]", "[■■■■□□□□□□]", "[■■■■■□□□□□]", "[■■■■■■□□□□]",
                 "[■■■■■■■□□□]", "[■■■■■■■■□□]", "[■■■■■■■■■□]", f"[■■■■■■■■■■] Connected! {computer_name} ({ip})"]

    # Displaying animation
    for i in range(len(animation)):
        time.sleep(0.2)
        sys.stdout.write("\r" + animation[i % len(animation)])
        sys.stdout.flush()

    print("\n")

    # Menu for selecting camera source
    cameras = input("""
    1) Phone
    2) This Computer Camera
    3) Multiple Cameras

    <(OBSERVER/$\Main)>
    │
    ╚══> """)

    method_choice = input("""
    1) Motion Detection Mode
    2) Facebook message Mode
    
    <(OBSERVER/$\Main)>
    ╚══> """)

    if cameras == "1":
        video_source = input("Enter the IP Webcam link for Camera: ")
        countdown_timer(5)
        detect_person_movement(video_source, method_choice)

    elif cameras == "2":
        video_source = 0  # Use the computer's camera
        countdown_timer(5)
        detect_person_movement(video_source, method_choice)

    elif cameras == "3":
        while True:
            try:
                num_cameras = int(input("Enter the number of cameras to monitor (1-4): "))
                if 1 <= num_cameras <= 4:
                    break
                print("Invalid choice. Please enter a number between 1 and 4.")
            except ValueError:
                print("Invalid input. Please enter a number.")

        camera_sources = []
        for i in range(num_cameras):
            while True:
                camera_choice = input(f"Camera {i+1}/{num_cameras}:\n1) Phone\n2) This Computer Camera\nChoice: ")
                if camera_choice in ["1", "2"]:
                    if camera_choice == "1":
                        video_source = input(f"Enter the IP Webcam link for Camera {i + 1}: ")
                    else:
                        video_source = 0
                    camera_sources.append(video_source)
                    break
                print("Invalid choice. Please enter 1 or 2.")

        time.sleep(1)
        countdown_timer(5)
        detect_person_movement_from_sources_2(camera_sources, k)
if __name__ == "__main__":

    k = Controller()

    main()

def detect_person_movement_multiple():
    while True:
        try:
            num_cameras = int(input("Enter the number of cameras to monitor (1-4): "))
            if 1 <= num_cameras <= 4:
                break
            print("Invalid choice. Please enter a number between 1 and 4.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    camera_sources = []
    for i in range(num_cameras):
        while True:
            camera_choice = cameras
            if camera_choice in ["1", "2"]:
                break
            print("Invalid choice. Please enter 1 or 2.")

        if camera_choice == "1":
            video_source = input(f"Enter the IP Webcam link for Camera {i+1}: ")
        else:
            video_source = 0

        camera_sources.append(video_source)

    # Add a delay of 1 second after opening the camera streams
    time.sleep(1)

    countdown_timer(5)  # Set the countdown time (seconds)

    detect_person_movement_from_sources_2(camera_sources)

def detect_person_movement_multiple_2():
    while True:
        try:
            num_cameras = int(input("Enter the number of cameras to monitor (1-4): "))
            if 1 <= num_cameras <= 4:
                break
            print("Invalid choice. Please enter a number between 1 and 4.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    camera_sources = []
    for i in range(num_cameras):
        while True:
            camera_choice = cameras
            if camera_choice in ["1", "2"]:
                break
            print("Invalid choice. Please enter 1 or 2.")

        if camera_choice == "1":
            video_source = input(f"Enter the IP Webcam link for Camera {i+1}: ")
        else:
            video_source = 0

        camera_sources.append(video_source)

    # Add a delay of 1 second after opening the camera streams
    time.sleep(1)

    countdown_timer(5)  # Set the countdown time (seconds)

    detect_person_movement_from_sources_2(camera_sources)

if cameras == "1":
    video_source = input("Enter the IP Webcam link for Camera: ")
    countdown_timer(5)
    detect_person_movement(video_source, method_choice)

elif cameras == "2":
    video_source = 0  # Use the computer's camera (change it to the appropriate camera index if needed)
    countdown_timer(5)
    detect_person_movement(video_source, method_choice)

elif cameras == "3":
    while True:
        try:
            num_cameras = int(input("Enter the number of cameras to monitor (1-4): "))
            if 1 <= num_cameras <= 4:
                break
            print("Invalid choice. Please enter a number between 1 and 4.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    camera_sources = []
    for i in range(num_cameras):
        while True:
            camera_choice = input(f"Camera {i+1}/{num_cameras}:\n1) Phone\n2) Computer\nChoice: ")
            if camera_choice in ["1", "2"]:
                if camera_choice == "1":
                    video_source = input(f"Enter the IP Webcam link for Camera {i + 1}: ")
                else:
                    video_source = 0
                camera_sources.append(video_source)
                break
            print("Invalid choice. Please enter 1 or 2.")

    time.sleep(1)
    countdown_timer(5)
    detect_person_movement_from_sources_2(camera_sources, k)