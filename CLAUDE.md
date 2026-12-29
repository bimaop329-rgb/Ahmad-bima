# Faceless YouTube channel

Videos are made with the skills in `animation-skills/` (third-party, MIT), linked into `.claude/skills/`.

## Cloud sessions
- Run `./setup-cloud.sh` once per new container, not `animation-skills/kit/setup.sh` (its download hosts are blocked).
- Before rendering: `export HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium GL=swiftshader`
- Put each video in `videos/<name>/`. Commit its source; rendered mp4s are gitignored, so send them to the user.
