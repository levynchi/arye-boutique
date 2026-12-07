"""
בתיאור סטי הניובורן: הבד הוא אינטרלוק 100% כותנה, בד רב-עונתי.
מחליף רק את המשפט המקורי מ-0046, כך שתיאור שנערך באדמין לא נדרס.
"""
from importlib import import_module

from django.db import migrations

copy = import_module('store.migrations.0046_newborn_sets_hebrew_copy')

OLD = 'מ-100% כותנה רכה ונעימה לעור העדין של התינוק.'
NEW = (
    'מבד אינטרלוק 100% כותנה: בד רב-עונתי, רך ונעים לעור העדין של התינוק, '
    'שמתאים ללבישה בקיץ ובחורף כאחד.'
)


def apply_copy(apps, schema_editor):
    Product = apps.get_model('store', 'Product')
    for product in Product.objects.filter(slug__in=copy.SETS, description__contains=OLD):
        product.description = product.description.replace(OLD, NEW)
        product.save(update_fields=['description'])


class Migration(migrations.Migration):

    dependencies = [
        ('store', '0051_pink_night_stories_copy'),
    ]

    operations = [
        migrations.RunPython(apply_copy, migrations.RunPython.noop),
    ]
