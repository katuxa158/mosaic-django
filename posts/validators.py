from django.core.exceptions import ValidationError
from PIL import Image


def validate_square_image(image):
    """Валидация квадратного изображения (1:1)"""
    try:
        image = Image.open(image)
        width, height = image.size

        if width != height:
            raise ValidationError(
                'Изображение должно быть квадратным (соотношение сторон 1:1). '
                f'Текущий размер: {width}x{height}'
            )

        if width < 300 or height < 300:
            raise ValidationError(
                'Минимальный размер изображения: 300x300 пикселей'
            )

        if width > 4096 or height > 4096:
            raise ValidationError(
                'Максимальный размер изображения: 4096x4096 пикселей'
            )

    except Exception as exception:
        raise ValidationError(f'Ошибка обработки изображения: {str(exception)}')