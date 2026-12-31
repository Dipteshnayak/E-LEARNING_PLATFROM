# ============================================================
#  elearning/middleware.py
#  Adds HTTP Range-request support so HTML5 <video> can seek
#  through MP4 files served by Django's dev server.
# ============================================================
import os
import re
from django.http import StreamingHttpResponse, HttpResponse


class RangeFileWrapper:
    """Wraps a file and yields chunks from a byte range."""
    def __init__(self, filelike, blksize=8192, offset=0, length=None):
        self.filelike = filelike
        self.blksize  = blksize
        self.remaining = length
        filelike.seek(offset)

    def __iter__(self):
        while self.remaining is None or self.remaining > 0:
            chunk_size = self.blksize if self.remaining is None else min(self.blksize, self.remaining)
            data = self.filelike.read(chunk_size)
            if not data:
                break
            if self.remaining is not None:
                self.remaining -= len(data)
            yield data


class VideoRangeMiddleware:
    """
    Intercepts requests for /media/lesson_videos/*.mp4 and
    handles HTTP Range requests so the browser can seek.
    """
    def __init__(self, get_response):
        self.get_response = get_response
        self._range_re = re.compile(r'bytes=(?P<start>\d+)-(?P<end>\d*)')

    def __call__(self, request):
        path = request.path

        # Only handle lesson video files
        if path.startswith('/media/lesson_videos/') and path.endswith('.mp4'):
            from django.conf import settings
            from urllib.parse import unquote
            # Strip leading slash and build full disk path
            unquoted_path = unquote(path)
            full_path = os.path.join(settings.MEDIA_ROOT, 'lesson_videos',
                                     os.path.basename(unquoted_path))

            if os.path.exists(full_path):
                file_size = os.path.getsize(full_path)
                range_header = request.META.get('HTTP_RANGE', '')

                if range_header:
                    m = self._range_re.match(range_header)
                    if m:
                        start = int(m.group('start'))
                        end   = int(m.group('end')) if m.group('end') else file_size - 1
                        end   = min(end, file_size - 1)
                        length = end - start + 1

                        f = open(full_path, 'rb')
                        resp = StreamingHttpResponse(
                            RangeFileWrapper(f, offset=start, length=length),
                            status=206,
                            content_type='video/mp4',
                        )
                        resp['Content-Length']  = str(length)
                        resp['Content-Range']   = f'bytes {start}-{end}/{file_size}'
                        resp['Accept-Ranges']   = 'bytes'
                        resp['Content-Disposition'] = 'inline'
                        return resp

                # Full file response (no Range header)
                f = open(full_path, 'rb')
                resp = StreamingHttpResponse(
                    RangeFileWrapper(f, length=file_size),
                    content_type='video/mp4',
                )
                resp['Content-Length'] = str(file_size)
                resp['Accept-Ranges']  = 'bytes'
                resp['Content-Disposition'] = 'inline'
                return resp

        return self.get_response(request)

