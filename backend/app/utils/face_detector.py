import imageio
import face_recognition
from PIL import Image, ImageDraw
import numpy as np


def detect_face_and_draw(video_path, output_path):
    """
    Process video frame by frame:
    - detect single face
    - draw bounding box (ROI)
    - save processed video
    - return ROI data from first detected frame
    """

    reader = imageio.get_reader(video_path)
    fps = reader.get_meta_data().get("fps", 24)

    writer = imageio.get_writer(output_path, fps=fps)

    roi_data = None
    frame_id = 0

    for frame in reader:
        frame_id += 1

        # Convert numpy frame to PIL
        pil_image = Image.fromarray(frame)
        draw = ImageDraw.Draw(pil_image)

        # Convert back to numpy for face_recognition
        np_frame = np.array(pil_image)

        face_locations = face_recognition.face_locations(np_frame)

        if face_locations:
            top, right, bottom, left = face_locations[0]

            # Draw rectangle WITHOUT OpenCV
            draw.rectangle(
                [(left, top), (right, bottom)],
                outline="red",
                width=4
            )

            # Save first ROI only
            if roi_data is None:
                roi_data = {
                    "frame_id": frame_id,
                    "x": left,
                    "y": top,
                    "width": right - left,
                    "height": bottom - top
                }

        # Save processed frame
        writer.append_data(np.array(pil_image))

        del draw

    writer.close()
    reader.close()

    return roi_data