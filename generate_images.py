from PIL import Image, ImageDraw
import random

WIDTH = 900
HEIGHT = 600


# ---------- IMAGE COLOR ----------
img1 = Image.new("RGB", (WIDTH, HEIGHT), (40, 90, 140))
draw = ImageDraw.Draw(img1)

# большой круг
draw.ellipse((100,150,350,400), outline="orange", width=8)

# ромб
draw.polygon([(500,150),(650,300),(500,450),(350,300)], outline="cyan", width=8)

# треугольник
draw.polygon([(700,100),(850,350),(550,350)], outline="red", width=8)

# случайные точки
for i in range(200):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    draw.point((x,y), fill="yellow")

img1.save("image_color.jpg")


# ---------- IMAGE GRAY ----------
img2 = Image.new("L", (WIDTH, HEIGHT), 60)
draw = ImageDraw.Draw(img2)

# большой прямоугольник
draw.rectangle((100,100,800,500), outline=200, width=6)

# круг
draw.ellipse((350,200,550,400), outline=255, width=6)

# крест
draw.line((0,0,WIDTH,HEIGHT), fill=180, width=6)
draw.line((WIDTH,0,0,HEIGHT), fill=180, width=6)

# горизонтальные линии
for y in range(0,HEIGHT,40):
    draw.line((0,y,WIDTH,y), fill=120, width=1)

img2.save("image_gray.jpg")


# ---------- IMAGE DRAW ----------
img3 = Image.new("RGB", (WIDTH, HEIGHT), (180,120,90))
draw = ImageDraw.Draw(img3)

# несколько кругов
draw.ellipse((100,100,250,250), outline="blue", width=5)
draw.ellipse((300,150,450,300), outline="green", width=5)
draw.ellipse((550,200,750,400), outline="white", width=5)

# лестница из прямоугольников
for i in range(5):
    draw.rectangle((50+i*60,400-i*30,120+i*60,470-i*30), outline="black", width=4)

# случайные линии
for i in range(20):
    x1 = random.randint(0,WIDTH)
    y1 = random.randint(0,HEIGHT)
    x2 = random.randint(0,WIDTH)
    y2 = random.randint(0,HEIGHT)
    draw.line((x1,y1,x2,y2), fill=(255,255,255), width=2)

img3.save("image_draw.jpg")


print("Созданы полностью новые изображения")
