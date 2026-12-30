import puppeteer from 'puppeteer-core';
import path from 'path';
import { fileURLToPath, pathToFileURL } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const htmlPath = path.join(__dirname, 'Khizar_Ahmad_CV.html');
const pdfPath = path.join(__dirname, 'Khizar_Ahmad_CV.pdf');
const chromePath = 'C:/Program Files/Google/Chrome/Application/chrome.exe';

const browser = await puppeteer.launch({
  executablePath: chromePath,
  headless: 'new',
  args: ['--no-sandbox', '--disable-setuid-sandbox', '--font-render-hinting=none'],
});

try {
  const page = await browser.newPage();
  await page.setViewport({ width: 794, height: 1123, deviceScaleFactor: 2 });
  await page.goto(pathToFileURL(htmlPath).href, { waitUntil: 'networkidle0' });
  await page.evaluate(() => document.fonts.ready);

  const metrics = await page.evaluate(() => {
    return Array.from(document.querySelectorAll('.page')).map((el, i) => {
      const style = getComputedStyle(el);
      const last = el.lastElementChild;
      const pageRect = el.getBoundingClientRect();
      const lastRect = last ? last.getBoundingClientRect() : pageRect;
      return {
        page: i + 1,
        clientHeight: Math.round(el.clientHeight),
        scrollHeight: Math.round(el.scrollHeight),
        overflowPx: Math.round(el.scrollHeight - el.clientHeight),
        bottomMarginRemainingPx: Math.round(pageRect.bottom - lastRect.bottom),
        paddingBottom: style.paddingBottom,
      };
    });
  });
  console.log('PAGE_METRICS:', JSON.stringify(metrics, null, 2));

  await page.pdf({
    path: pdfPath,
    format: 'A4',
    printBackground: true,
    margin: { top: '0mm', right: '0mm', bottom: '0mm', left: '0mm' },
    preferCSSPageSize: true,
    displayHeaderFooter: false,
  });
  console.log('PDF_SAVED:', pdfPath);
} finally {
  await browser.close();
}
