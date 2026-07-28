import sys
from PIL import Image

def find_book_box(image_path):
    img = Image.open(image_path).convert("RGBA")
    width, height = img.size
    
    # We want to find the bounding box of the NON-TRANSPARENT pixels.
    # But we want to ignore the bookmark at the bottom.
    # The book is wide. The bookmark is narrow.
    
    # For each row, count how many non-transparent pixels there are.
    row_widths = []
    for y in range(height):
        non_transparent = sum(1 for x in range(width) if img.getpixel((x, y))[3] > 10)
        row_widths.append(non_transparent)
        
    # The book has a large width (e.g., > width / 3).
    # The bookmark has a small width.
    top = 0
    while top < height and row_widths[top] < width * 0.3:
        top += 1
        
    bottom = height - 1
    while bottom >= 0 and row_widths[bottom] < width * 0.3:
        bottom -= 1
        
    # Find left and right using the middle row of the book
    mid_y = (top + bottom) // 2
    left = 0
    while left < width and img.getpixel((left, mid_y))[3] < 10:
        left += 1
        
    right = width - 1
    while right >= 0 and img.getpixel((right, mid_y))[3] < 10:
        right -= 1

    return left, top, right, bottom

def crop_exact(input_path, output_path):
    try:
        box = find_book_box(input_path)
        print(f"Calculated book box: {box}")
        
        # Add a tiny bit of inward crop to avoid any edge artifacts
        pad = 4
        left, top, right, bottom = box
        final_box = (left + pad, top + pad, right - pad, bottom - pad)
        
        img = Image.open(input_path)
        cropped = img.crop(final_box)
        cropped.save(output_path)
        print("Cropped successfully!")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    crop_exact("public/book-cover.png", "public/book-cover.png")
