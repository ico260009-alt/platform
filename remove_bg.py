import sys
from rembg import remove
from PIL import Image

def process_image(input_path, output_path):
    try:
        print("Opening image...")
        input_image = Image.open(input_path)
        
        print("Removing background...")
        # Remove background (returns an RGBA image)
        no_bg_image = remove(input_image)
        
        print("Cropping to bounding box...")
        # Get the bounding box of the non-zero alpha pixels
        bbox = no_bg_image.getbbox()
        if bbox:
            cropped_image = no_bg_image.crop(bbox)
        else:
            cropped_image = no_bg_image
            
        print("Saving image...")
        cropped_image.save(output_path)
        print("Done successfully!")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    process_image("public/book-cover.png", "public/book-cover.png")
