# VeRedact-PQ talk: slide deck

A 21-slide HTML presentation of VeRedact-PQ. It runs in any browser and is also hosted in Canva as a "Code" design.

| File | What it is |
|---|---|
| `deck/veredact-pq-talk.html` | **The presentation** (main version). |
| `deck/veredact-pq-talk-static.html` | The same presentation, but slide 2 ("Redacting a blockchain") opens fully built with no animation. |
| `deck/clean.html` | Source deck: the code of the original Canva design, with Canva's own loader scripts removed. All slide text and images live here. |
| `build.py` | Builds `deck/veredact-pq-talk.html` from `deck/clean.html`. Edit this file to change behaviour. |
| `build_static.py` | Builds the no-blockchain-animation copy from the main version. |
| `sm.js` | Draws the system model as vector graphics for the phase slides (Phases 1–6) and the system-model slide. |
| `icons.py`, `deck/system_model.png`, `deck/icons/` | Icons cut out of the system-model figure (`icons/boxes.json` holds where each icon sits). |

## Open it

- **In a browser:** download `deck/veredact-pq-talk.html` and double-click it (Chrome or Edge recommended, full screen with F11). It needs an internet connection only for the serif font of the system model.
- **In Canva:** the deck is in the owner's Canva account (design `veredact-pq-talk-animated.html`, and the copy `veredact-pq-talk-no-blockchain-animation.html`). Ask the repo owner to share them with you; then **Present** from Canva.

### Controls

Every motion runs on a click; nothing advances by itself.

- **Next** (one step per press): click the right part of the slide, or press → / Space / Enter / Page Down.
- **Back** (previous slide): click the left ~18 % of the slide, or press ← / Page Up.
- **Jump:** the dots at the bottom go to any slide; `veredact-pq-talk.html#s=10` opens slide 11.

## Continue the work

Requires Python 3 (standard library only; `icons.py` also needs Pillow and NumPy).

1. Edit the source:
   - slide text, layout, step-by-step reveals: `deck/clean.html`. Each slide is a `<section class="sl" data-steps="N">`; elements with `class="st" data-s="k"` appear on click *k*. Scripted step effects are in the `ACTL` list in the same file.
   - phase slides (zoom, which parts are coloured): `PH` in `sm.js` (coloured parts and the zoom box for each phase).
   - deck behaviour (timings, page-11 CORA layout, click-only stepping): `build.py`. Each change is a find-and-replace that must match exactly once, so the build stops if the source changes under it.
2. Rebuild, from this folder:
   ```
   python build.py          # -> deck/veredact-pq-talk.html
   python build_static.py   # -> deck/veredact-pq-talk-static.html
   ```
3. Check it: open the HTML in Chrome and click through. For the phase slides, serve the folder (`python -m http.server` in `deck/`) if a browser extension blocks `file://`.
4. Put it in Canva (owner or anyone with edit access):
   1. Open the Canva design, click **Uploads**, then **Upload files**, and pick the new HTML.
   2. Click the uploaded item, then choose **Replace current page**.
   3. Move the uploaded item to the Trash (its **…** menu) so Uploads doesn't fill with copies. **File → Version history** in Canva restores older versions.
5. Commit the changed sources **and** the rebuilt HTML.

## How the phase slides work

Each phase slide opens on the whole system model, then the camera zooms straight to that phase's part in one 1.3 s motion. Everything outside the phase fades to grey; the parts keep their size. The camera is two nested SVG groups (`.cam` scales about the centre, `.cam2` moves the centre point), which keeps the zoom path straight.
