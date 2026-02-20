#!/usr/bin/env python3
"""
Finger Counter using Computer Vision
Uses camera to detect and count fingers in real-time
"""

import cv2
import mediapipe as mp
import numpy as np

class FingerCounter:
    def __init__(self):
        # Initialize MediaPipe Hands
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        self.mp_drawing = mp.solutions.drawing_utils
        
        # Initialize webcam
        self.cap = cv2.VideoCapture(0)
        
    def count_fingers(self, hand_landmarks):
        """Count the number of extended fingers"""
        fingers = []
        
        # Thumb (special case due to different orientation)
        if hand_landmarks.landmark[self.mp_hands.HandLandmark.THUMB_TIP].x < hand_landmarks.landmark[self.mp_hands.HandLandmark.THUMB_IP].x:
            fingers.append(1)  # Thumb is extended
        else:
            fingers.append(0)
            
        # Other four fingers
        finger_tips = [
            self.mp_hands.HandLandmark.INDEX_FINGER_TIP,
            self.mp_hands.HandLandmark.MIDDLE_FINGER_TIP,
            self.mp_hands.HandLandmark.RING_FINGER_TIP,
            self.mp_hands.HandLandmark.PINKY_TIP
        ]
        
        finger_pips = [
            self.mp_hands.HandLandmark.INDEX_FINGER_PIP,
            self.mp_hands.HandLandmark.MIDDLE_FINGER_PIP,
            self.mp_hands.HandLandmark.RING_FINGER_PIP,
            self.mp_hands.HandLandmark.PINKY_PIP
        ]
        
        for tip, pip in zip(finger_tips, finger_pips):
            if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[pip].y:
                fingers.append(1)  # Finger is extended
            else:
                fingers.append(0)
                
        return sum(fingers)
    
    def run(self):
        """Main loop for finger detection"""
        print("Finger Counter Started!")
        print("Press 'q' to quit")
        print("Show your hand to the camera to count fingers")
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
                
            # Flip the frame horizontally for a later selfie-view display
            frame = cv2.flip(frame, 1)
            
            # Convert the BGR image to RGB
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Process the frame and find hands
            results = self.hands.process(rgb_frame)
            
            finger_count = 0
            hand_count = 0
            
            # Draw hand landmarks
            if results.multi_hand_landmarks:
                hand_count = len(results.multi_hand_landmarks)
                for hand_landmarks in results.multi_hand_landmarks:
                    # Draw landmarks on frame
                    self.mp_drawing.draw_landmarks(
                        frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
                    
                    # Count fingers
                    finger_count += self.count_fingers(hand_landmarks)
            
            # Display finger count and hand count
            cv2.putText(frame, f'Total Fingers: {finger_count}', (10, 70), 
                       cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 3)
            cv2.putText(frame, f'Hands: {hand_count}', (10, 120), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
            
            # Display instructions
            cv2.putText(frame, 'Press Q to quit', (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            # Show the frame
            cv2.imshow('Finger Counter', frame)
            
            # Break loop on 'q' press
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        # Cleanup
        self.cap.release()
        cv2.destroyAllWindows()
        self.hands.close()

def main():
    """Main function"""
    try:
        counter = FingerCounter()
        counter.run()
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure you have a camera connected and the required packages installed.")

if __name__ == "__main__":
    main()
