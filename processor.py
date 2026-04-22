import cv2
import numpy as np
from utils import show_image, save_image

def convert_grayscale(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    print("Converted to grayscale.")
    show_image("Grayscale", gray)
    save_image(gray, "images/output_grayscale.jpg")

def resize_image(img):
    width = int(input("Enter new width in pixels: "))
    height = int(input("Enter new height in pixels: "))
    resized = cv2.resize(img, (width, height))
    print(f"Image resized to {width}x{height}.")
    show_image("Resized", resized)
    save_image(resized, "images/output_resized.jpg")

def detect_edges(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 100, 200)
    print("Edge detection applied.")
    show_image("Edges", edges)
    save_image(edges, "images/output_edges.jpg")

def blur_image(img):
    blurred = cv2.GaussianBlur(img, (15, 15), 0)
    print("Gaussian blur applied.")
    show_image("Blurred", blurred)
    save_image(blurred, "images/output_blurred.jpg")

def rotate_image(img):
    angle = int(input("Enter rotation angle (e.g. 90, 180, 270): "))
    height, width = img.shape[:2]
    center = (width // 2, height // 2)
    matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
    rotated = cv2.warpAffine(img, matrix, (width, height))
    print(f"Image rotated by {angle} degrees.")
    show_image("Rotated", rotated)
    save_image(rotated, "images/output_rotated.jpg")

def flip_image(img):
    print("Flip options: 1=Horizontal  2=Vertical  3=Both")
    choice = input("Enter choice: ")
    flip_code = {"1": 1, "2": 0, "3": -1}
    if choice in flip_code:
        flipped = cv2.flip(img, flip_code[choice])
        print("Image flipped.")
        show_image("Flipped", flipped)
        save_image(flipped, "images/output_flipped.jpg")
    else:
        print("Invalid choice.")

def adjust_brightness(img):
    value = int(input("Enter brightness value (-100 to 100): "))
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)
    v = cv2.add(v, value)
    v = np.clip(v, 0, 255)
    final_hsv = cv2.merge((h, s, v))
    bright = cv2.cvtColor(final_hsv, cv2.COLOR_HSV2BGR)
    print(f"Brightness adjusted by {value}.")
    show_image("Brightness Adjusted", bright)
    save_image(bright, "images/output_brightness.jpg")