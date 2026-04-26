import os

from PIL import Image
from django.conf import settings

import grocery_store.constants as constants


def generate_images(image):
    img = Image.open(image)
    filename = os.path.basename(image)

    for size_name, size in constants.SIZES_IMAGE.items():
        img_copy = img.copy()
        img_copy.thumbnail(size)

        folder = os.path.join(
            settings.MEDIA_ROOT, constants.TO_PRODUCTS, size_name
        )
        os.makedirs(folder, exist_ok=True)

        img_copy.save(os.path.join(folder, filename))
