# Audio feedback

Use when: any game that plays UI or gameplay sound.

- [ ] [value] Routine UI foley stays short: hover or focus ticks about 20–60 ms and confirms about 80–150 ms (tuning start). (audio-feedback §1)
- [ ] [value] Sounds that can repeat rapidly apply subtle pitch variation (about ±3–5%, tuning start) or 3+ round-robin sample variants. (audio-feedback §2)
- [ ] [value] Dense sound streams enforce a retrigger cooldown floor (about 40–80 ms) and voice cap (about 3–5 voices) (tuning start). (audio-feedback §3)
- [ ] [look] Music ducks smoothly (about 6–12 dB over 150–300 ms, tuning start) during pause, dialogue, death and major fanfare. (audio-feedback §4)
- [ ] [value] Audio routes through independent persisted volume controls for Master, Music, SFX and UI (plus Voice when speech exists). (audio-feedback §5)
- [ ] [look] Impact, confirm and pickup sounds trigger from preloaded buffers on the visual contact frame within about 20–40 ms. (audio-feedback §6)
- [ ] [look] Focus ticks, confirms, backs and blocked cues are distinguishable by pitch contour and envelope, not volume alone. (audio-feedback §7)
- [ ] [look] Invalid moves and disabled presses use a short low muted thud rather than a loud harsh buzzer. (audio-feedback §8)
- [ ] [value] Non-diegetic HUD and menu foley route through a dry stereo bus clear of 3D world reverb and distance attenuation. (audio-feedback §9)
- [ ] [value] Audio creation and playback degrade without errors when autoplay or hardware is blocked, keeping all feedback readable visually. (audio-feedback §10)
