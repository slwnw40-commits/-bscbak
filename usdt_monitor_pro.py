import base64, gzip, pathlib

payload = pathlib.Path(__file__).with_name('usdt_monitor_pro.source.gz.b64').read_text(encoding='ascii')
source = gzip.decompress(base64.b64decode(payload)).decode('utf-8')
old = "                if saved_cursor is None:\n                    # First run/new wallet set: do not advance the cursor unless\n                    # the entire bounded historical window was verified.\n                    complete = history(\n                        urls, safe, {'0x' + a[2:].zfill(64) for a in current_wallets},\n                        anchor, pending\n                    )\n                    if not complete:\n                        seen_generation = -1\n                        stop_event.wait(min(30, 2 ** min(failures, 4)))\n                        continue\n                    cursor = safe + 1\n                    state_save(anchor, cursor)\n                    backfill_done_generation = requested_generation\n"
new = "                if saved_cursor is None:\n                    # First run: start at the current safe head; skip historical backfill.\n                    cursor = safe + 1\n                    state_save(anchor, cursor)\n                    backfill_done_generation = requested_generation\n                    print('Historical backfill skipped; live monitoring starts at block', cursor, flush=True)\n"
if old not in source:
    raise RuntimeError('Expected startup backfill block was not found; refusing to start unpatched source.')
source = source.replace(old, new, 1)
exec(compile(source, __file__ + ' (embedded source)', 'exec'), {'__name__': '__main__', '__file__': __file__})
