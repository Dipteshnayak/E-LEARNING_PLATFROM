"""
Generate course thumbnail images and fix video streaming.
Run: python generate_thumbnails.py
"""
import os, django
os.environ['DJANGO_SETTINGS_MODULE'] = 'elearning.settings.development'
django.setup()

from PIL import Image, ImageDraw, ImageFont
from apps.courses.models import Course

os.makedirs('media/course_thumbnails', exist_ok=True)

# Color schemes per course
SCHEMES = {
    'python': {'bg': [(79, 70, 229), (99, 102, 241)],  'label': 'Python'},
    'data':   {'bg': [(6, 182, 212),  (8, 145, 178)],   'label': 'Data Science'},
    'django': {'bg': [(16, 185, 129), (5, 150, 105)],   'label': 'Django'},
}

def pick_scheme(title):
    t = title.lower()
    if 'data' in t:   return SCHEMES['data']
    if 'django' in t: return SCHEMES['django']
    return SCHEMES['python']

def make_thumbnail(course):
    scheme = pick_scheme(course.title)
    W, H = 800, 450

    img = Image.new('RGB', (W, H))
    draw = ImageDraw.Draw(img)

    # Gradient background
    c1, c2 = scheme['bg']
    for y in range(H):
        t = y / H
        r = int(c1[0] + (c2[0]-c1[0]) * t)
        g = int(c1[1] + (c2[1]-c1[1]) * t)
        b = int(c1[2] + (c2[2]-c1[2]) * t)
        draw.line([(0, y), (W, y)], fill=(r, g, b))

    # Play button circle
    cx, cy, r = W//2, H//2 - 20, 55
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(255, 255, 255, 180))
    # Triangle
    pts = [(cx-18, cy-25), (cx-18, cy+25), (cx+30, cy)]
    draw.polygon(pts, fill=c1)

    # Course title text (simple, no custom font needed)
    title = course.title
    # Wrap title to 2 lines max
    words = title.split()
    line1, line2 = '', ''
    for w in words:
        if len(line1) < 30:
            line1 += w + ' '
        else:
            line2 += w + ' '

    try:
        font_large = ImageFont.truetype("arial.ttf", 36)
        font_small = ImageFont.truetype("arial.ttf", 22)
    except:
        font_large = ImageFont.load_default()
        font_small = font_large

    # Shadow + text
    y_text = H - 110
    for dx, dy in [(2,2),(1,1)]:
        draw.text((W//2 + dx, y_text + dy), line1.strip(), font=font_large,
                  fill=(0,0,0,120), anchor='mm')
    draw.text((W//2, y_text), line1.strip(), font=font_large,
              fill='white', anchor='mm')

    if line2.strip():
        y_text2 = y_text + 42
        for dx, dy in [(2,2)]:
            draw.text((W//2+dx, y_text2+dy), line2.strip(), font=font_large,
                      fill=(0,0,0,120), anchor='mm')
        draw.text((W//2, y_text2), line2.strip(), font=font_large,
                  fill='white', anchor='mm')

    # Category badge
    cat = course.category.name if course.category else ''
    if cat:
        draw.text((W//2, H - 25), cat.upper(), font=font_small,
                  fill=(255,255,255,180), anchor='mm')

    filename = f'course_thumbnails/thumb_{course.id}.jpg'
    img.save(f'media/{filename}', 'JPEG', quality=92)
    return filename

for course in Course.objects.all():
    fname = make_thumbnail(course)
    course.thumbnail = fname
    course.save(update_fields=['thumbnail'])
    print(f'✅ {course.title[:50]} → {fname}')

print('\nAll thumbnails generated!')

