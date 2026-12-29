# Faceless YouTube channel

Videos are made with the skills in `animation-skills/` (third-party, MIT), linked into `.claude/skills/`.

## Cloud sessions
- Run `./setup-cloud.sh` once per new container, not `animation-skills/kit/setup.sh` (its download hosts are blocked).
- Before rendering: `export HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium GL=swiftshader`
- Put each video in `videos/<name>/`. Commit its source; rendered mp4s are gitignored, so send them to the user.
- Never set `ctx.filter = 'blur(..)'` around a whole scene in stick-figure shots: there is no GPU, and it takes 12 s a frame. Use `blurLayer(ctx, px, c => {...})` from `web/lib.js` (our addition to the kit).
- `make.sh` counts scenes by lines containing `SHOTS.push` in `web/shots.js`. Scenes added through a helper need that text in a comment on their line, or they are silently not rendered. Check that `seg/` holds every shot.
