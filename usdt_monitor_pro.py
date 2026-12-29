import base64, gzip, pathlib

payload = pathlib.Path(__file__).with_name('usdt_monitor_pro.source.gz.b64').read_text(encoding='ascii')
source = gzip.decompress(base64.b64decode(payload)).decode('utf-8')
exec(compile(source, __file__ + ' (embedded source)', 'exec'), {'__name__': '__main__', '__file__': __file__})
