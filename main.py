import cv2
import os
import numpy as np
import matplotlib.pyplot as plt

RESULT_FOLDER = "results"


def prepare_results_folder():
    if not os.path.exists(RESULT_FOLDER):
        os.makedirs(RESULT_FOLDER)

    for file in os.listdir(RESULT_FOLDER):
        os.remove(os.path.join(RESULT_FOLDER, file))


def show_image(path, title):
    img = cv2.imread(path)
    cv2.imshow(title, img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# ЛАБОРАТОРНАЯ 1
def lab1_info():
    img = cv2.imread("image_color.jpg")

    print("HEIGHT:", img.shape[0])
    print("WIDTH:", img.shape[1])
    print("CHANNELS:", img.shape[2])

    path = f"{RESULT_FOLDER}/lab1_original.jpg"
    cv2.imwrite(path, img)

    show_image(path, "Original Image")


# ЛАБОРАТОРНАЯ 2
def lab2_pixel_change():
    img = cv2.imread("image_color.jpg")

    img[50:200, 50:200] = [0, 0, 255]

    path = f"{RESULT_FOLDER}/lab2_pixels.jpg"
    cv2.imwrite(path, img)

    show_image(path, "Pixel Change")


# ЛАБОРАТОРНАЯ 3
def lab3_channels():
    img = cv2.imread("image_color.jpg")

    b, g, r = cv2.split(img)

    cv2.imwrite(f"{RESULT_FOLDER}/blue.jpg", b)
    cv2.imwrite(f"{RESULT_FOLDER}/green.jpg", g)
    cv2.imwrite(f"{RESULT_FOLDER}/red.jpg", r)

    show_image(f"{RESULT_FOLDER}/blue.jpg", "Blue Channel")
    show_image(f"{RESULT_FOLDER}/green.jpg", "Green Channel")
    show_image(f"{RESULT_FOLDER}/red.jpg", "Red Channel")


# ЛАБОРАТОРНАЯ 4
def lab4_histogram():
    img = cv2.imread("image_color.jpg")

    color = ("b", "g", "r")

    for i, col in enumerate(color):
        hist = cv2.calcHist([img], [i], None, [256], [0, 256])
        plt.plot(hist, color=col)

    plt.title("Histogram")

    path = f"{RESULT_FOLDER}/histogram.png"
    plt.savefig(path)

    plt.show()


# ЛАБОРАТОРНАЯ 5
def lab5_manipulation():

    img = cv2.imread("image_color.jpg")

    if img is None:
        print("Image not found")
        return

    # перевод в оттенки серого
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # размытие для уменьшения шума
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    # усиление контраста
    equalized = cv2.equalizeHist(blur)

    # поиск границ
    edges = cv2.Canny(equalized, 50, 150)

    # сохранение результатов
    path_gray = f"{RESULT_FOLDER}/gray.jpg"
    path_edges = f"{RESULT_FOLDER}/edges.jpg"

    cv2.imwrite(path_gray, gray)
    cv2.imwrite(path_edges, edges)

    # показ результатов
    show_image(path_gray, "Gray Image")
    show_image(path_edges, "Edges")

# ЛАБОРАТОРНАЯ 6
def lab6_drawing():
    img = cv2.imread("image_draw.jpg")

    cv2.rectangle(img, (100, 100), (300, 300), (0, 0, 255), 4)
    cv2.circle(img, (500, 250), 120, (0, 255, 0), 4)

    path = f"{RESULT_FOLDER}/drawing.jpg"
    cv2.imwrite(path, img)

    show_image(path, "Drawing")


def menu():
    while True:

        print("\n----- IMAGE LABS -----")
        print("1 - Image info")
        print("2 - Change pixels")
        print("3 - Color channels")
        print("4 - Histogram")
        print("5 - Filters and edges")
        print("6 - Drawing")
        print("0 - Exit")

        choice = input("Choose lab: ")

        if choice == "1":
            lab1_info()

        elif choice == "2":
            lab2_pixel_change()

        elif choice == "3":
            lab3_channels()

        elif choice == "4":
            lab4_histogram()

        elif choice == "5":
            lab5_manipulation()

        elif choice == "6":
            lab6_drawing()

        elif choice == "0":
            break

        else:
            print("Wrong choice")


def main():
    prepare_results_folder()
    menu()


if __name__ == "__main__":
    main()
