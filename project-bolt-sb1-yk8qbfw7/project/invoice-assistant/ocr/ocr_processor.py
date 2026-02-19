from paddleocr import PaddleOCR
from PIL import Image
from pdf2image import convert_from_path
import tempfile
import os

class OCRProcessor:
    def __init__(self, use_gpu=False):
        self.ocr = PaddleOCR(use_angle_cls=True, lang='en', use_gpu=use_gpu, show_log=False)

    def extract_text_from_image(self, image_path):
        result = self.ocr.ocr(image_path, cls=True)

        if not result or not result[0]:
            return ""

        text_lines = []
        for line in result[0]:
            text_lines.append(line[1][0])

        return "\n".join(text_lines)

    def extract_text_from_pdf(self, pdf_path):
        with tempfile.TemporaryDirectory() as temp_dir:
            images = convert_from_path(pdf_path, output_folder=temp_dir)

            all_text = []
            for i, image in enumerate(images):
                temp_image_path = os.path.join(temp_dir, f'page_{i}.jpg')
                image.save(temp_image_path, 'JPEG')

                text = self.extract_text_from_image(temp_image_path)
                all_text.append(text)

            return "\n\n".join(all_text)

    def process_file(self, file_path):
        file_ext = os.path.splitext(file_path)[1].lower()

        if file_ext == '.pdf':
            return self.extract_text_from_pdf(file_path)
        elif file_ext in ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']:
            return self.extract_text_from_image(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_ext}")
