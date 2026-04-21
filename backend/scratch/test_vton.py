import os
import sys

# Add the current directory to path if needed
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pipeline import process_tryon

def test():
    user_img = r"c:\Users\prana\Desktop\user.jpg"
    garment_img = r"c:\Users\prana\Desktop\garment.jpg"
    
    if not os.path.exists(user_img) or not os.path.exists(garment_img):
        print(f"Error: Test images not found at {user_img} or {garment_img}")
        return

    with open(user_img, "rb") as f:
        user_bytes = f.read()
    with open(garment_img, "rb") as f:
        garment_bytes = f.read()

    try:
        print("Starting VTON test...")
        result = process_tryon(user_bytes, garment_bytes)
        print("Success! Result path:", result)
    except Exception as e:
        print("Failed with error:", str(e))

if __name__ == "__main__":
    test()
