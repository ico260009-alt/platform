from PIL import Image

img = Image.open('public/book-cover.png')
width, height = img.size

# The bookmark is at the bottom. We can just crop the bottom 100 pixels.
# Let's crop from (0, 0) to (width, height - 90)
cropped = img.crop((0, 0, width, height - 90))
cropped.save('public/book-cover.png')
print(f"Cropped from {height} to {height-90}")
