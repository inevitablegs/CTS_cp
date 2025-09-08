import mss

def capture_screen_region(capture_rect):
    """Capture a specific region of the screen."""
    try:
        with mss.mss() as sct:
            sct_img = sct.grab(capture_rect)
            return sct_img
    except Exception as e:
        print(f"[ERROR] Screen capture failed: {e}")
        return None

def convert_sct_image_to_pil(sct_img):
    """Convert the captured screen image to a Pillow Image."""
    from PIL import Image
    return Image.frombytes("RGB", sct_img.size, sct_img.bgra, "raw", "BGRX")