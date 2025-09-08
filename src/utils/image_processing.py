def convert_image_to_rgba(image):
    """Converts an image to RGBA format."""
    return image.convert("RGBA")

def resize_image(image, size):
    """Resizes an image to the specified size."""
    return image.resize(size)

def crop_image(image, box):
    """Crops an image to the specified bounding box."""
    return image.crop(box)

def save_image(image, path, format='PNG'):
    """Saves an image to the specified path in the given format."""
    image.save(path, format=format)

def load_image(path):
    """Loads an image from the specified path."""
    from PIL import Image
    return Image.open(path)