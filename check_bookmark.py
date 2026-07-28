from PIL import Image

img = Image.open('public/book-cover.png').convert("RGBA")
width, height = img.size

# Let's see how many non-transparent pixels each row has from the bottom up
for y in range(height-1, height - 100, -1):
    count = sum(1 for x in range(width) if img.getpixel((x, y))[3] > 10)
    print(f"Row {y}: {count} pixels")
