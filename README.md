# Squeakby

Guide the mouse cursor (or drag a finger) from START to FINISH. Don't touch the walls. 15 levels.

The whole game is `public/index.html`: plain JavaScript, no images, no libraries, no tracking. Open it in any browser to play.

- Difficulty: the `LEVELS` list at the top of the script. `g` = starting gap, `T` = seconds until the walls shut, `p` = path.
- Progress is kept only in the player's own browser.
- `public/_headers`: security settings, read by Cloudflare. It only allows the exact script and style in `public/index.html`,
  so **after any edit to `public/index.html` run `python3 update_headers.py`**, or the live game will not start.
