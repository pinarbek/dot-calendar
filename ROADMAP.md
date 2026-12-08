# Dot Calendar — roadmap and checklist

Status board for the project. Tick items as they land; keep this file honest rather than
optimistic. "Finalised" means the checklist under *Before the custom domain* is complete.

## Done

- [x] App built as a single dependency-free `index.html` (no build step)
- [x] Four languages (EN / ES / CA / TR), light and black themes
- [x] Holidays computed on-device for TR, ES, CAT, GB, DE, US
- [x] Notes, categories, palette and free colour picker
- [x] Reminders: in-app pop-up, chime, `.ics` export
- [x] Backup and restore through localStorage
- [x] PWA shell: manifest, service worker, icons
- [x] Smoke test suite — `tests/smoke.py`, 28 checks, all passing (2026-11-25)
- [x] Git repository published: https://github.com/pinarbek/dot-calendar (public)
- [x] Live on GitHub Pages: https://pinarbek.github.io/dot-calendar/
- [x] Live deployment verified in a real browser: 35 day dots, service worker registered,
      manifest and icons served, no script errors
- [x] NAS backup at `/Volumes/PROJECTS/olaCreative/dot-calendar`
- [x] Desktop layout bounded by its own column, so a tall window no longer puts the grid
      on top of the side list
- [x] Sundays filled in the contour colour; hovering a note uncovers its date properly
- [x] Month list, note count and legend moved into a slide-in panel; calendar screen is
      now one column holding only the month, the grid and the logo
- [x] Header note count sized like the weekday row instead of the header
- [x] Dot size derived from the free height and the month's row count. Fixed a six-row
      overflow that predated this work, and one the panel change introduced on tall windows
- [x] **Header stays side by side (A).** Stacking it, as the reference showed, costs ~10px
      of dot diameter; the owner chose the larger dots
- [x] Smoke test hardened: measures the lowest element rather than the grid, covers
      four-, five- and six-row months across nine window sizes. 147 checks

- [x] A note can be moved to another day by dragging its sticker, on mouse and on touch

- [x] Month-to-month dot size confirmed: a six-row month shrinks rather than scrolling

- [x] Several notes on one day, added with **+**, each with its own time, category and
      colour; all of them listed in the panel

## Before the custom domain

Device coverage is the gap. The owner's rule is iOS **and** Android, phone **and** tablet.

- [ ] Install and use on an iPhone (Safari → Add to Home Screen): layout, sticker reveal,
      reminder pop-up, offline after airplane mode
- [ ] Same on an Android phone (Chrome → Install app)
- [x] **Tablet checked, and the claim here was wrong:** an iPad in portrait never fell into
      the phone branch. Text showed at 768px and up all along. The real gap was 430–699px,
      where 75–87px dots were treated as phone-sized; sticker text now follows the dot, not
      the viewport
- Tablet is **not a target**: the owner asked for desktop and mobile only (25 Nov 2026).
  Work on an iPad-specific layout was tried and reverted. Two things were measured and are
  known, should it ever come up: on an iPad in portrait the month runs past the fold, and
  the reserved space for the hidden numeral leaves a gap above the month. Neither is to be
  fixed by changing the design. Do not enlarge the month name to fill that gap.
- [x] Weekday spelling settled: `WD3` holds mixed case (`Sun`, `Paz`, `Dom`, `Dg`) and the
      weekday row is uppercased in CSS, so one dictionary serves both. Shipped 25 Nov; the
      box was left unticked
- [ ] Check the reminder flow survives a real overnight gap (fires at the right local time,
      `fired` state not replayed)
- [x] Reminder delivery settled: no push when the app is closed. Stays opt-in, and `.ics`
      export is the answer for anything that must fire with the app shut
- [ ] Re-run `tests/smoke.py` and bump `VERSION` in `sw.js` before the final push

## Custom domain (parked until finalised)

- [ ] Pick the hostname (`takvim.` / `cal.` / `dot.` under `olacreative.es`)
- [ ] Cloudflare → DNS → `CNAME <name> → pinarbek.github.io`, proxy **DNS only** (grey cloud)
- [ ] Add a `CNAME` file to the repo, set the custom domain in Settings → Pages
- [ ] Wait for the Let's Encrypt certificate, then enable Enforce HTTPS
- [ ] Re-run the live check against the new hostname

## Promo video — awaiting the owner's decision

Not part of the app. Files live in `~/Desktop/Capcut_2026/dot-calendar-video` and on the NAS
under `olaCreative/dot-calendar/video`.

- [x] Recorded from the live site with Playwright, not generated. 1080×1440, the owner's
      format. The recording script is kept, so any scene can be re-shot by changing it
- [x] Second cut is a story, not a feature list: one woman's December, where each feature
      appears because the story needs it — the meeting moves from Wednesday to Thursday, so
      the drag is shown; its hour changes, so editing is shown. 33 seconds, silent
- [x] A numbered storyboard sheet was made so scenes can be approved by number
- [x] **Owner: "okay for now"** (8 Dec). The story cut stands as it is. She may want a
      different one later, so the recording script and the narration are now committed
      under `tools/`, with what was learned shooting it
- [ ] After approval: narration (~100 credits) re-recorded against the final scene lengths,
      then music (160 credits). Context shots, if wanted, come from ChatGPT and cost no
      Magnific credits — that is why the rulebook puts images there
- [ ] Open question raised with her: 33s against the 15–25s that works on Instagram.
      Dropping the panel and theme scenes would reach 25s without breaking the story

**Magnific credits spent so far: 172**, on the first narration, which the story cut replaces.
Approved ceiling was 294; a new ceiling of 450 was requested and not yet granted.

## Later, if the owner asks

- Sync across devices — costed in `docs/sync-options.md` (25 Nov 2026). Free at this size;
  the obstacle is accounts, complexity and data responsibility, not money. Three routes,
  recommendation B (a sync code, no accounts). Awaiting a decision. The same answer still
  settles reminders: no server, so no push to a closed app.
- More countries, regions, or local town holidays.
- A compact "widget" window mode for the desktop app.
- Logo size or position tweaks.
