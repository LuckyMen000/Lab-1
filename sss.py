# Лабораторные работы по обработке изображений
# Используется библиотека Pillow (PIL)

from PIL import Image, ImageDraw
import matplotlib.pyplot as plt
import os

RESULT_FOLDER = "results"


# создание папки для результатов
def prepare_results_folder():
    if not os.path.exists(RESULT_FOLDER):
        os.makedirs(RESULT_FOLDER)


# =============================
# ЛАБОРАТОРНАЯ 1
# Информация об изображении
# =============================

def lab1_info():

    try:
        img = Image.open("image_color.jpg")
    except:
        print("Файл изображения не найден")
        return

    width, height = img.size
    mode = img.mode

    print("Ширина:", width)
    print("Высота:", height)
    print("Цветовая модель:", mode)

    path = f"{RESULT_FOLDER}/lab1_original.jpg"
    img.save(path)

    img.show()


# =============================
# ЛАБОРАТОРНАЯ 2
# Работа с пикселями
# =============================

def lab2_pixels():

    try:
        img = Image.open("image_color.jpg")
    except:
        print("Файл изображения не найден")
        return

    pixels = img.load()

    # изменение области пикселей
    for x in range(50,200):
        for y in range(50,200):
            pixels[x,y] = (255,0,0)

    path = f"{RESULT_FOLDER}/lab2_pixels.jpg"
    img.save(path)

    img.show()


# =============================
# ЛАБОРАТОРНАЯ 3
# Цветовые каналы
# =============================

def lab3_channels():

    img = Image.open("image_color.jpg")

    r,g,b = img.split()

    r.save(f"{RESULT_FOLDER}/red.jpg")
    g.save(f"{RESULT_FOLDER}/green.jpg")
    b.save(f"{RESULT_FOLDER}/blue.jpg")

    # сборка обратно
    merged = Image.merge("RGB",(r,g,b))
    merged.save(f"{RESULT_FOLDER}/merged.jpg")

    print("Каналы сохранены")


# =============================
# ЛАБОРАТОРНАЯ 4
# Гистограмма изображения
# =============================

def lab4_histogram():

    img = Image.open("image_color.jpg")

    histogram = img.histogram()

    plt.title("Гистограмма изображения")
    plt.plot(histogram)

    path = f"{RESULT_FOLDER}/histogram.png"
    plt.savefig(path)

    plt.show()


# =============================
# ЛАБОРАТОРНАЯ 5
# Преобразование изображения
# =============================

def lab5_filters():

    img = Image.open("image_color.jpg")

    gray = img.convert("L")

    path = f"{RESULT_FOLDER}/gray.jpg"
    gray.save(path)

    gray.show()


# =============================
# ЛАБОРАТОРНАЯ 6
# Рисование фигур
# =============================

def lab6_draw():

    img = Image.open("image_draw.jpg")

    draw = ImageDraw.Draw(img)

    draw.rectangle((100,100,300,300), outline="red", width=4)
    draw.ellipse((400,100,600,300), outline="green", width=4)

    path = f"{RESULT_FOLDER}/drawing.jpg"
    img.save(path)

    img.show()


# =============================
# МЕНЮ ПРОГРАММЫ
# =============================

def menu():

    while True:

        print("\n----- IMAGE LABS -----")
        print("1 - Информация об изображении")
        print("2 - Изменение пикселей")
        print("3 - Цветовые каналы")
        print("4 - Гистограмма")
        print("5 - Преобразование в серый")
        print("6 - Рисование")
        print("0 - Выход")

        choice = input("Выберите лабораторную: ")

        if choice == "1":
            lab1_info()

        elif choice == "2":
            lab2_pixels()

        elif choice == "3":
            lab3_channels()

        elif choice == "4":
            lab4_histogram()

        elif choice == "5":
            lab5_filters()

        elif choice == "6":
            lab6_draw()

        elif choice == "0":
            break

        else:
            print("Неверный выбор")


def main():

    prepare_results_folder()

    menu()


if __name__ == "__main__":
    main()
