import cv2

def begin_capture():
    # Open the default camera
    cam = cv2.VideoCapture(0)

    # Get the default frame dim
    frame_width = int(cam.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cam.get(cv2.CAP_PROP_FRAME_HEIGHT))

    # Define the codec and create VideoWriter Object
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter('output.mp4', fourcc, 20.0, (frame_width, frame_height))
    return cam, out 

def capture_frame(camera):
    _, frame = camera.read()
    return frame

# Optional
def write_frame(frame, out):
    # Write the frame to the output file
    out.write(frame)
    
    # Display the captured frame
    cv2.imshow('Camera', frame)

def end_capture(cam, out):
    # Release the capture and writer objects
    cam.release()
    out.release()
    cv2.destroyAllWindows()