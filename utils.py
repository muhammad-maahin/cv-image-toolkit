import cv2
import os

def load_image(path):
    img = cv2.imread(path)
    if img is None:
        print(f"Error: Could not load image from {path}")
        return None
    print(f"Image loaded successfully: {path}")
    return img

def save_image(img, output_path):
    cv2.imwrite(output_path, img)
    print(f"Image saved to: {output_path}")

def show_image(title, img):
    cv2.imshow(title, img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def get_image_info(img):
    height, width = img.shape[:2]
    print(f"Width: {width}px  Height: {height}px")