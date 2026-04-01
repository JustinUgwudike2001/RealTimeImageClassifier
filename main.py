from stream_data import collect_data

if __name__ == "__main__":
    print("main")

    cam, out = collect_data.begin_capture()

    frame = collect_data.capture_frame(cam)
    print(frame.shape)

    collect_data.end_capture(cam, out)