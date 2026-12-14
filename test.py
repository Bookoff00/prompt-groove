"""Run with Python 3, Playwright and Chromium."""
import os, math, wave, tempfile
from array import array
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw, tempfile.TemporaryDirectory() as tmp:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or None)
    page = browser.new_page(viewport=dict(width=390,height=844))
    errors = []
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    page.click('#save')
    page.fill('textarea[aria-label="Style"]','音'*1001)
    assert page.locator('output.bad').count()==1
    page.click('#compare')
    assert 'Style' in page.inner_text('#diff')
    page.reload()
    page.on('dialog',lambda d:d.accept())
    page.click('#restore')
    assert page.input_value('textarea[aria-label="Style"]').startswith('Progressive')
    page.select_option('#voice',index=1)
    page.click('#build')
    assert 'NO VOCALS' not in page.input_value('textarea[aria-label="Lyrics / Meta"]')
    with page.expect_download() as dl:
        page.click('#export')
    assert 'Female vocal' in dl.value.path().read_text()
    for hz,expected in [([261.63,329.63,392],'C major'),([220,261.63,329.63],'A minor'),([], '—')]:
        path=Path(tmp)/'test.wav'
        with wave.open(str(path),'wb') as w:
            w.setparams((1,2,12000,0,'NONE',''))
            w.writeframes(array('h',(int(8500*math.exp(-6*(i%6000)/12000)*sum(math.sin(2*math.pi*f*i/12000) for f in hz)) for i in range(96000))).tobytes())
        page.set_input_files('#file',path)
        page.wait_for_selector('#player')
        page.click("#mark")
        assert "00:00 Intro" in page.inner_text("#parts")
        page.click("#parts button:last-child")
        actual=page.inner_text('#analysis')
        print(actual,page.inner_text('#timeline'))
        assert expected in actual and ('120 BPM' if hz else '— BPM') in actual
        assert page.inner_text('#timeline').splitlines()[-1].split()==[{'C major':'C','A minor':'Am','—':'—'}[expected]]*4
    assert not errors,errors
    browser.close()
