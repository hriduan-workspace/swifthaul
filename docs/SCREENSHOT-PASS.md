# Screenshot pass report

Date: 1 January 2027
Scope: 6 routes x 2 themes x 5 widths = 60 screenshots.
Widths: mobile 390x844 and tablet 768x1024 and laptop 1280x800 and PC 1920x1080 and TV 2560x1440.
Harness: `tools/screenshot_pass.py`. Shots land in `../screenshots/<date>/{dark,light}/`.

## Result: blocked in this environment

0 of 60 screenshots captured. The only Chrome binary on this machine
(`/opt/meta-chromium/chrome`) refuses headless startup with
"Hatch WebGL domain policy is required for browser startup".
No other browser engine is installed. That guard was not bypassed.
No mock render is presented as a screenshot.

## Layout audit fixes made instead

Static breakpoint audit of the CSS found three real risks. All three were fixed and retested:

1. Tablet header overflow. At 768px the brand plus five nav links plus theme and quote actions exceeded the wrap width. Navigation now collapses to the menu button at 900px and below.
2. Tall sticky mobile header. The quote action wrapped to a full second row. On small screens the header now shows brand and menu and theme only. Quote actions remain in page content.
3. Narrow footer squeeze. Network footer rows now stack at 480px and below. Brand subline hides at that width and headings wrap safely.

Automated tests pass with zero failures after the fixes, including new checks for the 480px and 900px breakpoints.

## Still owed

Real screenshots in both themes at the five widths, plus Hriduan phone retest as the final visual check. Run the harness where a headless browser is allowed:

```bash
CHROME_BIN=/path/to/chrome python3 tools/screenshot_pass.py
```
