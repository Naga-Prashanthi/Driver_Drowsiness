from scipy.spatial import distance as dist
import cv2
import dlib
from imutils import face_utils

class DrowsinessDetector:
    def __init__(self, predictor_path="shape_predictor_68_face_landmarks.dat"):
        """Initialize the face detector and landmark predictor."""
        self.detector = dlib.get_frontal_face_detector()
        try:
            self.predictor = dlib.shape_predictor(predictor_path)
        except RuntimeError:
            print(f"[ERROR] Model file '{predictor_path}' not found.")
            print("Please download it and place it in the project folder.")
            self.predictor = None
            
        # Get the indexes of the facial landmarks for the left and right eye
        (self.lStart, self.lEnd) = face_utils.FACIAL_LANDMARKS_IDXS["left_eye"]
        (self.rStart, self.rEnd) = face_utils.FACIAL_LANDMARKS_IDXS["right_eye"]

    @staticmethod
    def calculate_ear(eye):
        """Calculate the Eye Aspect Ratio (EAR)."""
        # Compute the euclidean distances between the two sets of vertical eye landmarks
        A = dist.euclidean(eye[1], eye[5])
        B = dist.euclidean(eye[2], eye[4])

        # Compute the euclidean distance between the horizontal eye landmark
        C = dist.euclidean(eye[0], eye[3])

        # Compute the eye aspect ratio
        ear = (A + B) / (2.0 * C)
        return ear

    def detect_eyes(self, gray_frame):
        """Detect eyes in the frame and calculate their EAR."""
        # Detect faces in the grayscale frame
        rects = self.detector(gray_frame, 0)
        eyes_info = []

        for rect in rects:
            if self.predictor is None:
                continue
            
            # Determine the facial landmarks for the face region
            shape = self.predictor(gray_frame, rect)
            shape = face_utils.shape_to_np(shape)

            # Extract the left and right eye coordinates
            leftEye = shape[self.lStart:self.lEnd]
            rightEye = shape[self.rStart:self.rEnd]

            # Calculate the EAR for both eyes
            leftEAR = self.calculate_ear(leftEye)
            rightEAR = self.calculate_ear(rightEye)

            # Average the eye aspect ratio together for both eyes
            ear = (leftEAR + rightEAR) / 2.0
            
            # Prepare convex hulls for drawing on the frame
            leftEyeHull = cv2.convexHull(leftEye)
            rightEyeHull = cv2.convexHull(rightEye)
            
            eyes_info.append({
                'ear': ear,
                'left_hull': leftEyeHull,
                'right_hull': rightEyeHull
            })

        return eyes_info
