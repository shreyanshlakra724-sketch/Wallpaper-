import math
import random
import sys

from PIL import Image, ImageDraw

WIDTH,HEIGHT = 1280,720

seed = int(sys.argv[1]) if len(sys.argv) > 1 else random.randint(0, 2**32-1)
rng = random.Random(seed)
print(f"Seed: {seed}")

hue = rng.randrange(0,360)

def colour(hue_shift, sturation, lightness):
    return f"hsl({(hue+hue_shift)%360},{sturation}%,{lightness}%)"

image = Image.new("RGB", (WIDTH, HEIGHT), colour(0, 0, 100))
draw = ImageDraw.Draw(image)

for y in range(HEIGHT):
    for x in range(WIDTH):
        if rng.random() < 0.01:
            draw.point((x, y), fill=colour(rng.randrange(-30, 30), rng.randrange(50, 100), rng.randrange(20, 80)) )

sun_x = rng.randrange(WIDTH // 5, WIDTH * 4 // 5)
sun_y = rng.randrange(HEIGHT // 6, HEIGHT // 2)
r = rng.randrange(80, 200)
draw.ellipse([sun_x - r, sun_y - r, sun_x + r, sun_y + r], fill=colour(20, 90, 94))

image.save(f"output_{seed}.png")