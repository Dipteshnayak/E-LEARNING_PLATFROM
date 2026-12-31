"""
Update all lessons to use the local video files.
Run with: python update_lesson_videos.py
"""
import os, django
os.environ['DJANGO_SETTINGS_MODULE'] = 'elearning.settings.development'
django.setup()

from apps.courses.models import Course, Lesson

# Mapping: course title keyword → video filename in media/lesson_videos/
VIDEO_MAP = {
    'Python Programming Bootcamp': 'lesson_videos/python_bootcamp.mp4',
    'Data Science':                'lesson_videos/data_science_python.mp4',
    'Django Web Development':      'lesson_videos/django_web_dev.mp4',
}

updated = 0
for course in Course.objects.all():
    # Find which video to use for this course
    video_file = None
    for keyword, path in VIDEO_MAP.items():
        if keyword.lower() in course.title.lower():
            video_file = path
            break

    if not video_file:
        print(f"⚠  No video matched for course: {course.title}")
        continue

    lessons = Lesson.objects.filter(module__course=course)
    for lesson in lessons:
        lesson.video_file = video_file
        # Clear the old YouTube URL so the template prefers local file
        lesson.video_url = ''
        lesson.save(update_fields=['video_file', 'video_url'])
        updated += 1
        print(f"  ✅ {course.title[:40]!r} → Lesson {lesson.id}: {lesson.title[:45]!r}")

print(f"\nDone! Updated {updated} lessons with local video files.")

