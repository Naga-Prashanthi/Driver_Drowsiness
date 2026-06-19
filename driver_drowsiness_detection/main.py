import cv2
import imutils
from detector import DrowsinessDetector
from alarm import Alarm

# Constants for drowsiness detection
EAR_THRESHOLD = 0.25
CONSECUTIVE_FRAMES = 45 # Assuming ~15 FPS, 45 frames ≈ 3 seconds

def main():
    print("[INFO] Initializing system...")
    
    # Initialize the detector and alarm
    detector = DrowsinessDetector("shape_predictor_68_face_landmarks.dat")
    alarm = Alarm("alarm.wav")
    
    # State variables
    counter = 0
    total_blinks = 0
    alarm_on = False

    print("[INFO] Starting video stream...")
    vs = cv2.VideoCapture(0)

    while True:
        ret, frame = vs.read()
        if not ret:
            print("[ERROR] Failed to capture video from webcam")
            break

        # Resize the frame and convert it to grayscale for Dlib
        frame = imutils.resize(frame, width=600)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detect eyes and calculate EAR
        eyes_info = detector.detect_eyes(gray)
        
        status_text = "Awake"
        status_color = (0, 255, 0)
        ear_value = 0.0

        if len(eyes_info) > 0:
            # We assume there's one primary face driving
            eye_data = eyes_info[0]
            ear_value = eye_data['ear']
            
            # Draw eye contours (visualizing landmarks)
            cv2.drawContours(frame, [eye_data['left_hull']], -1, (0, 255, 0), 1)
            cv2.drawContours(frame, [eye_data['right_hull']], -1, (0, 255, 0), 1)

            # Check for drowsiness based on EAR
            if ear_value < EAR_THRESHOLD:
                counter += 1

                # If eyes are closed for a sufficient number of frames, sound the alarm
                if counter >= CONSECUTIVE_FRAMES:
                    status_text = "DROWSY"
                    status_color = (0, 0, 255)
                    
                    if not alarm_on:
                        alarm_on = True
                        alarm.start()

                    # Draw an alarm warning on the frame
                    cv2.putText(frame, "DROWSINESS DETECTED - WAKE UP!", (10, 30),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            else:
                # If the eyes were closed for a short time (a valid blink), increment total
                if counter >= 2 and counter < CONSECUTIVE_FRAMES:
                    total_blinks += 1
                
                # Reset counter and alarm since the driver opened their eyes
                counter = 0
                if alarm_on:
                    alarm_on = False
                    alarm.stop()

        # Display Driver Status, EAR, and Blink count on the video feed
        cv2.putText(frame, f"Status: {status_text}", (10, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, status_color, 2)
        cv2.putText(frame, f"Blinks: {total_blinks}", (450, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f"EAR: {ear_value:.2f}", (450, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        # Show the frame
        cv2.imshow("Driver Drowsiness Detection System", frame)
        
        # Break the loop if 'q' is pressed
        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break

    # Cleanup operations
    print("[INFO] Cleaning up...")
    alarm.stop()
    cv2.destroyAllWindows()
    vs.release()

if __name__ == "__main__":
    main()
