import django, os
os.environ['DJANGO_SETTINGS_MODULE'] = 'elearning.settings.development'
django.setup()
from apps.courses.models import Course, Lesson

print('=== Course Thumbnails ===')
for c in Course.objects.all():
    print(f'  [{c.id}] {c.title[:45]} | thumbnail={repr(str(c.thumbnail))}')

print()
print('=== Lesson Video Files (first 6) ===')
for l in Lesson.objects.all()[:6]:
    vf = str(l.video_file) if l.video_file else ''
    url = l.video_file.url if l.video_file else 'NO FILE'
    # Check if file actually exists on disk
    if vf:
        full = os.path.join('media', vf)
        exists = os.path.exists(full)
    else:
        exists = False
    print(f'  Lesson {l.id}: db_path={repr(vf)} | url={url} | disk_exists={exists}')

print()
print('=== Files in media/lesson_videos/ ===')
folder = 'media/lesson_videos'
if os.path.exists(folder):
    for f in os.listdir(folder):
        size = os.path.getsize(os.path.join(folder, f))
        print(f'  {f}  ({size/1024/1024:.1f} MB)')
else:
    print('  folder does not exist!')

