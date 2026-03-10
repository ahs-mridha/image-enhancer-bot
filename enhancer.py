import cv2
from PIL import Image
import numpy as np
from realesrgan import RealESRGAN
import torch

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

model = RealESRGAN(device, scale=4)
model.load_weights('RealESRGAN_x4.pth')


def enhance_image(input_path, output_path):

    image = Image.open(input_path).convert("RGB")

    sr_image = model.predict(image)

    sr_image.save(output_path)