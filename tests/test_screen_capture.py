import pytest
from src.utils.screen_capture import capture_region

def test_capture_region(mocker):
    mock_sct = mocker.patch('mss.mss')
    mock_sct.return_value.grab.return_value = mocker.Mock(bgra=b'\x00\x00\x00\x00', size=(100, 100))

    region = {
        'top': 0,
        'left': 0,
        'width': 100,
        'height': 100
    }
    
    image = capture_region(region)
    
    assert image.size == (100, 100)
    assert image.mode == 'RGB'  # Ensure the image is in RGB mode
    assert image.getdata()  # Ensure there is pixel data in the image

def test_capture_region_invalid(mocker):
    mock_sct = mocker.patch('mss.mss')
    mock_sct.return_value.grab.side_effect = Exception("Screen capture failed")

    region = {
        'top': 0,
        'left': 0,
        'width': 100,
        'height': 100
    }
    
    with pytest.raises(Exception) as excinfo:
        capture_region(region)
    
    assert "Screen capture failed" in str(excinfo.value)