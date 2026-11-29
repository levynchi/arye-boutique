"""
שם הדפס בעברית ותיאור חדש לארבעת מארזי 3 הטטרות (80×80), עם פסקה על הייצור במפעל.

התיאור הקודם תיאר את שני מארזי Night Stories כ"אינדיאנים וכוכבים", אבל בכחול יש
ינשופים, ירח וכוכבים. לכן התיאור נכתב מחדש לפי התמונות.
מוצר שתת-הכותרת שלו כבר לא באנגלית, או שהתיאור שלו כבר לא התיאור מהייבוא, לא משתנה.
"""
from django.db import migrations

ORIGINAL_DESCRIPTION_START = 'מארז 3 חיתולי טטרה עשוי'

BODY = (
    'המארז כולל שלושה חיתולי טטרה במידה 80×80 ס״מ: שניים מודפסים ואחד בלבן חלק. '
    'החיתולים עשויים 100% כותנה טטרה רכה ונושמת, שמתרככת עם כל כביסה, ומתאימים '
    'לעיטוף, לכיסוי, להנקה ולעגלה.'
)

FACTORY = (
    'את ההדפסים אנחנו מדפיסים על הבד בכמות קטנה, ואת החיתולים גוזרים ותופרים אצלנו, '
    'במפעל המשפחתי שלנו בישראל. מכל הדפס יש רק כמות מוגבלת.'
)

# slug: (תת-כותרת מקורית באנגלית, שם ההדפס בעברית, משפט פתיחה)
PACKS = {
    '3Blue_Horse_and_Zigzag_muslin_Baby_swaddles': (
        'Blue Horse and Zigzag', 'סוסים וזיגזג בכחול',
        'טטרה אחת עם זיגזג בכחול, אפור וסגול, ואחת עם סוסים קטנים ועלים בכחול ובסגול-אפור.',
    ),
    '3_pink_horse_and_Zigzag_muslin_Baby_swaddles': (
        'Horse and Zigzag', 'סוסים וזיגזג בוורוד',
        'טטרה אחת עם זיגזג בוורוד ואפור, ואחת עם סוסים קטנים ועלים בגווני אלמוג.',
    ),
    '3_Blue_Night_Stories_muslin_Baby_swaddles': (
        'Blue Night Stories', 'סיפורי לילה בכחול',
        'טטרה אחת עם ינשופים וירח, ואחת עם כוכבים מצוירים, בגווני תכלת וכחול.',
    ),
    '3_Pink_Night_Stories_muslin_Baby_swaddles': (
        'Pink Night Stories', 'סיפורי לילה בוורוד',
        'טטרה אחת עם אוהלים קטנים ונקודות צבעוניות, ואחת עם כוכבים מצוירים, בגווני ורוד ואלמוג.',
    ),
}


def apply_copy(apps, schema_editor):
    Product = apps.get_model('store', 'Product')

    for slug, (original_subtitle, print_name, opening) in PACKS.items():
        product = Product.objects.filter(slug=slug).first()
        if product is None or (product.subtitle or '').strip() != original_subtitle:
            continue
        product.subtitle = print_name
        fields = ['subtitle']
        if (product.description or '').strip().startswith(ORIGINAL_DESCRIPTION_START):
            product.description = f'{opening}\n\n{BODY}\n\n{FACTORY}'
            fields.append('description')
        product.save(update_fields=fields)


class Migration(migrations.Migration):

    dependencies = [
        ('store', '0049_newborn_sets_sewn_in_house'),
    ]

    operations = [
        migrations.RunPython(apply_copy, migrations.RunPython.noop),
    ]
