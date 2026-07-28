import sys
from PIL import Image, ImageDraw

def remove_black_bg(input_path, output_path):
    try:
        img = Image.open(input_path).convert("RGBA")
        
        # Create a copy to flood fill with a unique color
        # to find the background mask
        mask_img = img.copy().convert("RGB")
        ImageDraw.floodfill(mask_img, (0, 0), (255, 0, 255), thresh=20)
        ImageDraw.floodfill(mask_img, (img.width-1, 0), (255, 0, 255), thresh=20)
        ImageDraw.floodfill(mask_img, (0, img.height-1), (255, 0, 255), thresh=20)
        ImageDraw.floodfill(mask_img, (img.width-1, img.height-1), (255, 0, 255), thresh=20)
        
        # Now, any pixel in mask_img that is (255, 0, 255) is the background.
        # Make those pixels transparent in the original image.
        data = img.getdata()
        mask_data = mask_img.getdata()
        
        new_data = []
        for d, m in zip(data, mask_data):
            if m == (255, 0, 255):
                new_data.append((0, 0, 0, 0))
            else:
                new_data.append(d)
                
        img.putdata(new_data)
        
        # Also crop to bounding box just in case
        bbox = img.getbbox()
        if bbox:
            img = img.crop(bbox)
            
        img.save(output_path)
        print("Successfully removed black background.")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    input_file = r"C:\Users\MSI\.gemini\antigravity-ide\brain\f7eefe76-583d-481c-b49f-0632147ed41f\media__1785241683092.png"
    output_file = r"public\book-cover.png"
    remove_black_bg(input_file, output_file)
