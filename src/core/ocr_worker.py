from PySide6.QtCore import QThread, Signal
import easyocr
import numpy

class OcrWorker(QThread):
    finished = Signal(str)
    error = Signal(str)

    def __init__(self, pil_image):
        super().__init__()
        self.pil_image = pil_image
        self.reader = easyocr.Reader(['en'], gpu=False)

    def run(self):
        try:
            image_np = numpy.array(self.pil_image)
            result = self.reader.readtext(image_np)
            recognized_texts = [text for bbox, text, conf in result]
            full_text = "\n".join(recognized_texts)
            self.finished.emit(full_text)
        except Exception as e:
            self.error.emit(f"An error occurred during OCR: {repr(e)}")