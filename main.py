from utils import load_image, get_image_info
from processor import (
    convert_grayscale,
    resize_image,
    detect_edges,
    blur_image,
    rotate_image,
    flip_image,
    adjust_brightness
)

def main():
    print("=" * 40)
    print("  Smart Image Processing Toolkit")
    print("=" * 40)

    image_path = "images/test.jpg"
    img = load_image(image_path)

    if img is None:
        return

    get_image_info(img)

    while True:
        print("\n--- Select Operation ---")
        print("1. Convert to Grayscale")
        print("2. Resize Image")
        print("3. Edge Detection")
        print("4. Blur Image")
        print("5. Rotate Image")
        print("6. Flip Image")
        print("7. Adjust Brightness")
        print("8. Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":
            convert_grayscale(img)
        elif choice == "2":
            resize_image(img)
        elif choice == "3":
            detect_edges(img)
        elif choice == "4":
            blur_image(img)
        elif choice == "5":
            rotate_image(img)
        elif choice == "6":
            flip_image(img)
        elif choice == "7":
            adjust_brightness(img)
        elif choice == "8":
            print("\nExiting toolkit. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

main()