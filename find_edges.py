from PIL import Image

img = Image.open('public/book-cover.png').convert("L")
width, height = img.size

y = height // 2
pixels = [img.getpixel((x, y)) for x in range(width)]

# Find left edge (first dark pixel)
left = 0
for x in range(width):
    if pixels[x] < 150:
        left = x
        break

# Find right edge
right = width - 1
for x in range(width - 1, -1, -1):
    if pixels[x] < 150:
        right = x
        break

# Find top edge
x = width // 2
top = 0
for y in range(height):
    if img.getpixel((x, y)) < 150:
        top = y
        break

# Find bottom edge
bottom = height - 1
for y in range(height - 1, -1, -1):
    if img.getpixel((x, y)) < 150:
        bottom = y
        break

print(f"Book Bounding Box: left={left}, top={top}, right={right}, bottom={bottom}")
