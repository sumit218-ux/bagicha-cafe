# Bagichaa Cafe website

One-page, phone-first site for Bagichaa Cafe, Bally, Howrah.
Live at https://bagicha-cafe.pages.dev. Every push to `main` publishes it through Cloudflare Pages.

- `index.html`: the live page, in one file. It is built, so don't edit it by hand.
- `source/src.html`: edit this one. The WhatsApp number, map link, opening hours and menu are at the top of the script, under "Edit these".
- `source/photos/`: replace a photo by keeping its file name.
- `source/build.py`: run `python3 source/build.py` after any change to rebuild `index.html`, then commit both.
- `_redirects`: sends visitors who open the source files on the website to the home page.

## Still to confirm
- Coffee and Desserts are sample items and cannot be ordered. Add the real ones, then remove `sample: 1`.
- Which phone number is on WhatsApp (currently 93301 67864).
- Opening hours: the site uses District (closed Thursday, 9:00 am to 12:15 pm and 5:15 to 10:00 pm). Google says closed Tuesday, 10:30 am to 10 pm.
- Prices, which come from the menu on District.
- The Google rating (4.7 from 316 reviews, December 2026) is typed in, so update it now and then.
- Permission for the photos, which come from the same listing, or replace them.
