import sys
from PIL import Image, ImageChops

def crop_book(input_path, output_path):
    try:
        img = Image.open(input_path).convert("RGB")
        
        # Get the background color from the top-left pixel
        bg_color = img.getpixel((0, 0))
        
        # Create a background image of the same size
        bg_image = Image.new("RGB", img.size, bg_color)
        
        # Find the difference
        diff = ImageChops.difference(img, bg_image)
        
        # Convert to grayscale
        diff = diff.convert("L")
        
        # Threshold to remove slight variations in background
        # Any difference greater than 30 is considered part of the book
        mask = diff.point(lambda p: 255 if p > 30 else 0)
        
        bbox = mask.getbbox()
        if bbox:
            print(f"Found bounding box: {bbox}")
            # Add a small padding (e.g. 10 pixels)
            pad = 10
            bbox = (
                max(0, bbox[0] - pad),
                max(0, bbox[1] - pad),
                min(img.width, bbox[2] + pad),
                min(img.height, bbox[3] + pad)
            )
            cropped = Image.open(input_path).crop(bbox)
            cropped.save(output_path)
            print("Cropped image saved successfully!")
        else:
            print("Could not find a bounding box.")
            
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    crop_book("public/book-cover.png", "public/book-cover.png")
