# Playtesting Control — Unfocused Window Workflow (Endless Sky / The Orville)

## When to use
- Verifying built binary loads, parses, and responds to input without activating/staling the user's browser
- Testing new data/content without touching normal saves
- Capturing actual gameplay screenshots (not terminal descriptions) for evidence

## Always-on rules (embed in every test)
- Browser is the active visible window; game must stay unfocused (do NOT `wmctrl -ia` or `focus_app` unless user explicitly approves foreground delivery).
- Separate test HOME (`HOME=/tmp/endless-test-home` or equivalent); never write to `~/.local/share/EndlessSky` or user saves.
- Original source/assets/config untouched; dynamics/edit changes only via tracked files with build verification.
- Verify with real captures (`xwd -id <winid>` → `ffmpeg` → `vision_analyze`) — never claim navigation or gameplay from exit codes or command output alone.
- If a capability's setup is the blocker (missing `xdotool`, empty `sounds/`, missing build binary), fix the setup (install/command/config) and document; never hard-code "does not work".

## Exact procedure (verified in session)
1. Find real game PID: `pgrep -P <bash-wrapper>` or `pgrep -a -f 'endless-sky' | grep -v bash` (avoid wrapper PID).
2. Find window: `wmctrl -lp | grep <pid>` → note hex ID (e.g., `0x04e00008`). Confirm with `xwininfo -id <id>`.
3. Confirm unfocused state: browser `wmctrl -l | grep Firefox` active; game present but not active.
4. Captures: `xwd -id <id> -out /tmp/es_before.xwd`; convert `ffmpeg -y -i /tmp/es_before.xwd /tmp/es_before.png`; analyze with `vision_analyze`.
5. Deliver input (different technique per attempt — never identical retry): `xdotool key --window <id> space`, `xdotool mousemove --window <id> <x> <y> click 1`, `xvkbd -window <id> -text " \n"`.
6. Capture after: `xwd -id <id>` → `ffmpeg` → `vision_analyze`. Compare to baseline.
7. Report: window survives? screen changed? gameplay visible (ship/HUD)? If changed to new menu/form, identify; if still title, state honestly; if input fails at tool layer ("No active window" from computer_use), diagnose (full-screen compositing) and use `xdotool`/`xvkbd` instead — never repeat the same failed technique.

## Pitfalls
- `computer_use` `key` reports "No active window" for full-screen composited games; use `xdotool --window` or `xvkbd` as primary, `computer_use` only for vision verification of captured images.
- Do NOT use `wmctrl -ia` / `focus_app` when user wants unfocused control; activation is only permitted with explicit approval.
- `gnome-screenshot -f` / `import` work as alternatives if `xwd` unavailable; prefer `xwd` because it targets exact window ID.
- Navigation requires calibrated interaction (button target, sequence), not just generic input — do not claim gameplay entry from title-screen persistence alone.
- Always verify build with `./build/endless-sky --parse-assets` (0 errors) before declaring a mod update complete; document warning delta with `grep -v 'Sound '`.
