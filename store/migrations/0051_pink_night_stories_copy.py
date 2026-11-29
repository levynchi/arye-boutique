"""
השלמה ל-0050: באתר החי התיאור של מארז Pink Night Stories לא זוהה כתיאור מהייבוא
(כנראה תו נסתר בתחילתו), ולכן לא הוחלף. כאן הזיהוי הוא לפי התוכן.
"""
from importlib import import_module

from django.db import migrations

copy = import_module('store.migrations.0050_small_swaddle_packs_hebrew_copy')

SLUG = '3_Pink_Night_Stories_muslin_Baby_swaddles'
OLD_MARKER = 'אינדיאנים וכוכבים'


def apply_copy(apps, schema_editor):
    Product = apps.get_model('store', 'Product')
    product = Product.objects.filter(slug=SLUG, description__contains=OLD_MARKER).first()
    if product is None:
        return
    _, _, opening = copy.PACKS[SLUG]
    product.description = f'{opening}\n\n{copy.BODY}\n\n{copy.FACTORY}'
    product.save(update_fields=['description'])


class Migration(migrations.Migration):

    dependencies = [
        ('store', '0050_small_swaddle_packs_hebrew_copy'),
    ]

    operations = [
        migrations.RunPython(apply_copy, migrations.RunPython.noop),
    ]
