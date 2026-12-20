
CUTS = [0, R['s3']-.15, R['s5']-.15, R['s7']-.15, R['s9']-.15, R['s11']-.15, R['s13']-.15, DUR]

async def main(mode, args):
    html = os.path.join(OUT, 'page.html'); open(html, 'w').write(HTML)
    errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': W, 'height': H})
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file://' + html); await pg.wait_for_timeout(1200)
        await pg.evaluate('document.fonts.ready')
        if mode == 'frames':
            for a in args:
                t = float(a); await pg.evaluate(f'setT({t})')
                await pg.screenshot(path=f'{OUT}/f_{t:05.2f}.jpg', type='jpeg', quality=88)
        else:
            idx = [int(x) for x in args] if args else list(range(len(CUTS) - 1))
            for i in idx:
                a, z = CUTS[i], CUTS[i+1]; n0, n1 = round(a * FPS), round(z * FPS)
                tmp = f'{OUT}/s{i:02d}.part.mp4'
                ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', str(FPS), '-i', '-',
                                       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
                for f in range(n0, n1):
                    await pg.evaluate(f'setT({f / FPS})')
                    ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
                ff.stdin.close()
                if ff.wait() != 0: raise SystemExit('ffmpeg')
                os.replace(tmp, f'{OUT}/s{i:02d}.mp4'); print('Szene', i, flush=True)
            with open(f'{OUT}/list.txt', 'w') as f:
                for i in range(len(CUTS) - 1): f.write(f"file 's{i:02d}.mp4'\n")
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/list.txt', '-c', 'copy', f'{OUT}/video.mp4'], check=True)
        await b.close()
    print('Fehler:', errs)

if __name__ == '__main__':
    asyncio.run(main(sys.argv[1], sys.argv[2:]))
