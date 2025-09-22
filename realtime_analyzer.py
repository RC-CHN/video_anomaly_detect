import cv2
import numpy as np
import argparse

def realtime_analyze_video(video_path, variance_threshold=10.0):
    """
    Analyzes a video in real-time, displaying each frame and overlaying
    a warning if the frame's variance is below a certain threshold.
    """
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Error: Could not open video {video_path}")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    wait_time = int(1000 / fps) if fps > 0 else 33

    cv2.namedWindow("Real-time Analyzer", cv2.WINDOW_NORMAL)

    frame_num = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            print("End of video or cannot read frame.")
            break

        # --- Analysis ---
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        variance = np.var(gray)

        # --- Visualization ---
        display_text = f"Frame: {frame_num} | Variance: {variance:.2f}"
        
        if variance < variance_threshold:
            # Bad frame detected
            color = (0, 0, 255) # Red
            cv2.putText(frame, "BAD FRAME DETECTED", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
            cv2.putText(frame, display_text, (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
        else:
            # Good frame
            color = (0, 255, 0) # Green
            cv2.putText(frame, display_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

        cv2.imshow("Real-time Analyzer", frame)

        # Press 'q' to quit
        if cv2.waitKey(wait_time) & 0xFF == ord('q'):
            break
        
        frame_num += 1

    cap.release()
    cv2.destroyAllWindows()
    print("Analyzer closed.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Real-time video frame analyzer.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument("video_path", help="Path to the video file to analyze.", default="data/output.mp4", nargs='?')
    parser.add_argument("--variance-threshold", type=float, default=200.0, help="Threshold for variance to detect bad frames.")
    args = parser.parse_args()

    realtime_analyze_video(args.video_path, args.variance_threshold)