import pytest
from src.core.ocr_worker import OcrWorker
from PIL import Image
import numpy as np

def test_ocr_worker_initialization():
    # Create a dummy image for testing
    dummy_image = Image.fromarray(np.zeros((100, 100, 3), dtype=np.uint8))
    
    # Initialize the OcrWorker with the dummy image
    ocr_worker = OcrWorker(dummy_image)
    
    # Assert that the worker is initialized correctly
    assert ocr_worker.pil_image.size == (100, 100)

def test_ocr_worker_perform_ocr(mocker):
    # Create a dummy image for testing
    dummy_image = Image.fromarray(np.zeros((100, 100, 3), dtype=np.uint8))
    
    # Initialize the OcrWorker
    ocr_worker = OcrWorker(dummy_image)
    
    # Mock the perform_ocr method to simulate OCR processing
    mocker.patch.object(ocr_worker, 'perform_ocr', return_value="Test text")
    
    # Run the worker
    ocr_worker.run()
    
    # Assert that the finished signal emits the expected text
    ocr_worker.finished.connect(lambda text: assert text == "Test text")