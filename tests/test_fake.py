import cv2
import numpy as np
import pytest

from src.fake_generator import make_dot_grid
from src.detect_dots import detect_dots
from src.pipeline import run_pipeline


def test_5x5_grid(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    image = make_dot_grid(5)
    path = tmp_path / "fake_5x5.png"
    cv2.imwrite(str(path), image)

    assert detect_dots(str(path)) == 25


def test_7x7_grid(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    image = make_dot_grid(7)
    path = tmp_path / "fake_7x7.png"
    cv2.imwrite(str(path), image)

    assert detect_dots(str(path)) == 49


def test_9x9_grid(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    image = make_dot_grid(9)
    path = tmp_path / "fake_9x9.png"
    cv2.imwrite(str(path), image)

    assert detect_dots(str(path)) == 81


def test_blank_image(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    image = np.full((500, 500, 3), 255, dtype=np.uint8)
    path = tmp_path / "blank.png"
    cv2.imwrite(str(path), image)

    assert detect_dots(str(path)) == 0


def test_fake_png_rejected(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    image = make_dot_grid(5)
    path = tmp_path / "fake_kolam.png"
    cv2.imwrite(str(path), image)

    with pytest.raises(ValueError):
        run_pipeline(str(path))