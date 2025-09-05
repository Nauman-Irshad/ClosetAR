import cv2

def capture_user_image(output_path="user_image.jpg"):
    cam = cv2.VideoCapture(0)
    print("Press SPACE to capture image or ESC to cancel.")

    while True:
        ret, frame = cam.read()
        cv2.imshow("Capture User Image", frame)

        key = cv2.waitKey(1)
        if key % 256 == 27:  # ESC key
            print("Capture cancelled.")
            break
        elif key % 256 == 32:  # SPACE key
            cv2.imwrite(output_path, frame)
            print(f"Image saved as {output_path}")
            break

    cam.release()
    cv2.destroyAllWindows()