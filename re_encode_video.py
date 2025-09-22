import cv2
import os
import shutil

def re_encode_video_via_bitmaps(input_path, output_path, temp_frame_folder='data/temp_frames'):
    """
    Reads a video, saves each frame as a bitmap image, and then re-assembles
    the frames into a new video file. This is a robust way to fix decoding issues.
    """
    # --- 1. Setup and Cleanup ---
    # Clean up temp folder from previous runs if it exists
    if os.path.exists(temp_frame_folder):
        shutil.rmtree(temp_frame_folder)
    os.makedirs(temp_frame_folder)

    output_dir = os.path.dirname(output_path)
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # --- 2. Decode Video to Bitmaps ---
    cap = cv2.VideoCapture(input_path)
    if not cap.isOpened():
        print(f"Error: Could not open video {input_path}")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    print(f"Step 1: Decoding video to frames in '{temp_frame_folder}'...")
    frame_count = 0
    while True:
        print(f"Attempting to read frame {frame_count}...")
        ret, frame = cap.read()
        if not ret:
            print(f"Failed to read frame {frame_count} or end of video reached.")
            break
        # Save frame as a PNG image (lossless)
        frame_filename = os.path.join(temp_frame_folder, f"frame_{frame_count:06d}.png")
        cv2.imwrite(frame_filename, frame)
        frame_count += 1
    
    print(f"Decoding complete. {frame_count} frames saved.")
    cap.release()

    # --- 3. Re-encode from Bitmaps ---
    print(f"Step 2: Re-encoding frames into '{output_path}'...")
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    if not out.isOpened():
        print(f"Error: Could not open video writer for {output_path}")
        return

    for i in range(frame_count):
        frame_filename = os.path.join(temp_frame_folder, f"frame_{i:06d}.png")
        frame = cv2.imread(frame_filename)
        out.write(frame)

    print("Re-encoding complete.")
    out.release()

    # --- 4. Final Cleanup ---
    print(f"Step 3: Cleaning up temporary files...")
    shutil.rmtree(temp_frame_folder)
    print("Cleanup complete.")

    cv2.destroyAllWindows()

if __name__ == '__main__':
    input_video_path = 'data/data.mp4'
    output_video_path = 'data/output.mp4'
    re_encode_video_via_bitmaps(input_video_path, output_video_path)