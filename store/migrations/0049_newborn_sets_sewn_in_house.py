"""
בתיאור סטי הניובורן: גם התפירה נעשית אצלנו, לא רק ההדפסה והגזירה.
מחליף רק את המשפט המקורי מ-0046, כך שתיאור שנערך באדמין לא נדרס.
"""
from importlib import import_module

from django.db import migrations

copy = import_module('store.migrations.0046_newborn_sets_hebrew_copy')

OLD = 'את ההדפס אנחנו מדפיסים על הבד בכמות קטנה וגוזרים אצלנו, במפעל המשפחתי שלנו בישראל.'
NEW = (
    'את ההדפס אנחנו מדפיסים על הבד בכמות קטנה, ואת הסט גוזרים ותופרים אצלנו, '
    'במפעל המשפחתי שלנו בישראל.'
)


def apply_copy(apps, schema_editor):
    Product = apps.get_model('store', 'Product')
    for product in Product.objects.filter(slug__in=copy.SETS, description__contains=OLD):
        product.description = product.description.replace(OLD, NEW)
        product.save(update_fields=['description'])


class Migration(migrations.Migration):

    dependencies = [
        ('store', '0048_large_swaddles_hebrew_copy'),
    ]

    operations = [
        migrations.RunPython(apply_copy, migrations.RunPython.noop),
    ]
