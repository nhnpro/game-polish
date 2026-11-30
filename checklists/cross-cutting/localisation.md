# Localisation

Use when: any screen that shows text, even if only one language ships today.

- [ ] [value] Containers are sized for translation growth: 200–300% for strings of 10 characters or fewer, falling to about 130% above 70. (typography-numbers §16)
- [ ] [value] No text is baked into images. (typography-numbers §19)
- [ ] [value] Every shipped language has glyphs, with fallback fonts matched in weight and height. (typography-numbers §20)
- [ ] [value] Stacked marks (Vietnamese capitals, Thai tone marks) are not clipped, and those scripts get a line height of about 1.4–1.5. (typography-numbers §21)
- [ ] [value] Chinese and Japanese line-break rules are on, and Korean breaks only at spaces. (typography-numbers §29)
- [ ] [value] Game text blocks are at most 80 glyphs per line, or 40 for Chinese, Japanese and Korean. (typography-numbers §23)
- [ ] [value] Numbers, dates and currency are formatted by a locale-aware formatter. (typography-numbers §7)
- [ ] [value] A number and its unit stay on one line, with the symbol placed by the locale. (typography-numbers §8)
- [ ] [value] Each text element has an overflow policy, and truncation never hides the distinguishing end of a string. (typography-numbers §22)
- [ ] [value] Automatic shrinking is not used to absorb long translations across sibling labels. (typography-numbers §18)
- [ ] [value] Right-to-left locales mirror the layout and the navigation directions. (touch-responsive §19)
- [ ] [value] Optical centring is re-checked with each shipped font, including fallbacks. (optical-alignment §14)
- [ ] [value] Subtitles keep their length limit in every language. (accessibility §8)
- [ ] [value] Text scales to 200% in the longest language without clipping. (accessibility §17)
- [ ] [value] Confirm copy names the object and the consequence, so it survives translation without a vague "Are you sure?". (hierarchy-actions §7)
- [ ] [value] Player-facing strings use complete parameterized plural-aware templates, never concatenated English fragments. (typography-numbers §35)
- [ ] [value] Screens pass a pseudolocalization stress test (30–50% longer bracketed strings with tall accents and RTL where supported). (typography-numbers §36)
