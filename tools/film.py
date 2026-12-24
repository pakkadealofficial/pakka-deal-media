import sys, asyncio, pathlib, subprocess
async def main(name, times=None, dur=14.0, fps=30):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto(pathlib.Path(name+'.html').resolve().as_uri()); await pg.evaluate('document.fonts.ready')
        if times:
            for t in times:
                await pg.evaluate(f'setT({t})'); await pg.screenshot(path=f'{name}_t{t}.png')
        else:
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',name+'.tmp.mp4'],stdin=subprocess.PIPE)
            for i in range(int(dur*fps)):
                await pg.evaluate(f'setT({i/fps})'); ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            ff.stdin.close(); ff.wait(); pathlib.Path(name+'.tmp.mp4').rename(name+'.mp4')
        await b.close()
n=sys.argv[1]; ts=[float(x) for x in sys.argv[2:]]
asyncio.run(main(n, ts or None))
