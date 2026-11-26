# Deep research: UI/UX design for games (2026-11-27)

The verified evidence is lopsided. Accessibility for text and subtitles has firm, numeric platform conventions. HUD design has a small amount of peer-reviewed but narrow research. Latency is the only area with real measurements. On accessibility, the Xbox Accessibility Guidelines (XAG) 101, 102 and 104 and the Game Accessibility Guidelines (GAG) give concrete numbers. Minimum default text body height is 26 px at 1080p on console and 18 px on PC. Text must scale to 200%. Contrast is 4.5:1 for standard text, 3:1 for large text, and 7:1 in high-contrast mode. Subtitle lines are about 40 characters, at most 2 lines on screen, on a background with adjustable opacity. AbleGamers' APX framework adds a design philosophy: offer flexible challenge, and fix Access barriers before Challenge barriers. For HUD design, empirical FPS studies show that no display type wins for every kind of information. A diegetic ammo counter beat HUD options, but HUD health displays beat diegetic ones. This contradicts the common practitioner rule of going diegetic wherever possible. Whether removing the HUD raises immersion appears to depend on player expertise, and that evidence rests on very small samples. On responsiveness, studies measure roughly linear drops in performance and experience as latency rises, but the size of the drop depends heavily on the task: about 4.4 points per 100 ms for navigation, and about 20-50% for aiming and steering tasks. No claims survived verification on menus and input-device switching, onboarding and tutorials, game-feel techniques (input buffering, hit-stop, juice), or mobile/F2P monetisation and dark patterns. Those parts of the question remain unanswered.

## Verified findings

### high confidence (3-0 (x2 merged))

Text size (XAG 101): sizes are measured as body height (descender + x-height + ascender). Minimum default text at launch is 26 px at 1080p (52 px at 4K) on console, 18 px at 1080p (36 px at 4K) on PC/VR, and 18 px at 100 DPI on mobile/streaming, scaling linearly (72 px at 400 DPI). Players should be able to scale text to 200% of these minimums without losing content, functionality or meaning. Icons and glyphs should scale with the text, and scaled text should never require scrolling both horizontally and vertically inside one UI. Platform screen magnification does not count as a fix for small text.

Evidence: Both claims passed verification 3-0 and match the live XAG 101 page (dated 2026-11-13) nearly word for word. These are 'should' guidelines, not certification requirements. They are conventions that appear to adapt WCAG 1.4.4 and 1.4.10, not values measured for games.

Sources: https://learn.microsoft.com/en-us/gaming/accessibility/guidelines ; https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101

### high confidence (3-0 (x3 merged))

Contrast (XAG 102): standard-size text and visual elements that carry important gameplay information need at least 4.5:1 contrast against their background. Large-scale elements need at least 3:1. A high-contrast mode (light, dark or both) should be offered, and when it is on every UI element should reach at least 7:1. 'Large' depends on platform: 52 px at 1080p (104 px at 4K) on console, 36 px at 1080p (72 px at 4K) on PC/VR, and 36 px at 100 DPI on mobile, scaling linearly. This definition only decides which contrast threshold applies. It is not a minimum text size. Logos and decorative elements are exempt, and on a non-solid background contrast is measured against the lowest-contrast area.

Evidence: Three claims merged, each passed 3-0, all checked verbatim against the current XAG 102 page. The ratios mirror WCAG AA and AAA, so they are convention, not game-specific measurement. Microsoft itself warns that some players with cognitive or reading disabilities find high-contrast UIs harder to read, and recommends making contrast configurable.

Sources: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102

### high confidence (3-0 (x4 merged))

Subtitles: XAG 104 and GAG agree on lines of no more than about 40 characters and no more than 2 lines on screen, with 3 only in exceptional cases. Text should be mixed case and sit on a solid or semi-opaque background ('letterboxing'), ideally with an outline or shadow too. XAG adds that players should be able to set the background colour and its opacity from 0 to 100%. The speaker should be named whenever the speaker changes. Subtitles should be on by default or adjustable before the game starts. GAG adds a minimum subtitle size of 46 px at 1080p, either by default or through an option.

Evidence: Four claims merged, each passed 3-0, from two independent primary guideline bodies that agree. These are practitioner conventions with no cited readability study behind them. Broadcast standards land in a similar range (BBC about 37 characters per line, Netflix about 42), according to verifier recall that was not checked in this session.

Sources: https://learn.microsoft.com/en-us/gaming/accessibility/guidelines ; https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/104 ; https://gameaccessibilityguidelines.com/if-any-subtitles-captions-are-used-present-them-in-a-clear-easy-to-read-way/

### high confidence (3-0 (x3 merged))

AbleGamers' APX framework has 22 design patterns: 12 Access patterns (controls and presentation, for example Second Channel, Clear Text, Flexible Controllers) and 10 Challenge patterns (for example Slow It Down, Helping Hand, Bypass, Save Early, Save Often). APX defines accessibility as adding flexibility to challenge, not removing it. When time or budget is limited, it says to fix Access barriers (input and perception) before Challenge barriers.

Evidence: Three claims merged, each passed 3-0, from the framework owner's own page and the APX OneSheet. One secondary interview gives a count of 26 patterns, probably from an earlier draft. The prioritisation is framework guidance, not an empirical result.

Sources: https://accessible.games/apx

### medium confidence (3-0 (x2 merged))

HUD vs diegetic displays: no single display type is best for every kind of information, so choose by task. In a peer-reviewed FPS lab study (Peacocke et al., 2018; within-subjects; about 20 participants per experiment), a diegetic number-on-weapon ammo counter worked best: 0.68 shots fired on an empty clip, about 35% fewer than icons-on-HUD. For health, HUD displays beat diegetic ones (blood splatter, in-world). Weapon displays showed no difference. For navigation, a navigation line and a rotating mini-map beat a compass. The authors say their results 'do not support existing recommendations to use alternative displays whenever possible'.

Evidence: Two claims merged, each passed 3-0, from one peer-reviewed journal paper. Limits: FPS only, a single custom Unity testbed, small samples. The three HUD ammo displays did not differ significantly from one another, so calling icons-on-HUD 'worst' is loose.

Sources: https://www.yorku.ca/mack/ec2018.html

### medium confidence (2-1)

Fagerholt & Lorentzon (2009) is the source of the widely used taxonomy of game UI along two axes. One axis is diegesis (does the element exist in the game fiction?). The other is spatiality (is it placed in the 3D game space?). This gives four categories: non-diegetic, meta, spatial and diegetic. Conventional HUDs sit in the non-spatial, non-diegetic quadrant.

Evidence: Split vote 2-1. The wording was checked verbatim in the thesis. It is an unreviewed master's thesis scoped to FPS games, and the taxonomy is conceptual, not an empirical finding. Its 'diegetic when appropriate' advice is the very recommendation that Peacocke et al. later failed to support.

Sources: https://publications.lib.chalmers.se/records/fulltext/111921.pdf

### low confidence (3-0 on scoped claims; overreaching versions refuted)

Removing the HUD may raise immersion for expert players but not for novices, so judge interface choices with player expertise in mind. In Iacovides et al. (CHI PLAY 2015, Study 2, N=24, Battlefield 3), the interaction on overall immersion was not significant (p=0.051, partial eta squared 0.178). Experts' mean immersion was 133.83 without the HUD versus 119.00 with it. Interactions on Cognitive Involvement (p<.05) and Control (p<.01) were significant, both higher for experts without the HUD. Novices were essentially unchanged. A small thesis study (RIT 2012) likewise found no significant difference in questionnaire-measured spatial immersion between a diegetic-HUD game and a non-diegetic-HUD game.

Evidence: Four claims merged, each passed 3-0. However, the stronger claim that removing the HUD increased expert immersion was refuted 1-2. Expert cells had only 6 and 4 participants, and the overall effect was borderline. Study 1 in the same paper leaned the other way. The RIT study compared two different games, which confounds HUD type, and it is not peer-reviewed. Its eye-tracking claim was refuted 0-3.

Sources: https://discovery-pp.ucl.ac.uk/1470398/1/chip0179-iacovidesA.pdf ; https://eprints.whiterose.ac.uk/id/eprint/130581/ ; https://repository.rit.edu/theses/5755/

### low confidence (3-0)

In a small qualitative test (n=5, Mirror's Edge plus one Bioshock compass condition), every participant ranked having no navigation aid as best for game experience. The aids rated most usable were the least preferred for experience, suggesting a trade-off between usability and immersion. Players who lost their sense of direction under stress also lost flow.

Evidence: Passed 3-0, but the source is an unreviewed 2009 master's thesis with n=5 and no statistics. 3 of the 5 also said one aid (runner vision) improved their experience. Treat this as a hypothesis, not a finding.

Sources: https://publications.lib.chalmers.se/records/fulltext/111921.pdf

### medium confidence (3-0 / 2-1 / 3-0 merged)

Latency hurts performance and experience roughly linearly, and how much depends heavily on the task. In a 30-person first-person navigation study with no latency compensation (Liu & Claypool, CHI '22), raising total latency from 25 to 375 ms made scores more than 25% worse. Experience (QoE) fell from about 4 to about 2.2 on a 5-point scale, which the authors describe as 'nearly 60%'. That works out to about 4.4 points of score percent per 100 ms (R^2=0.93). Earlier work cited in the paper found much larger effects: about 30% and 50% per 100 ms for steering tasks, and about 20% per 100 ms in CS:GO. In NVIDIA's crowdsourced KovaaK's aim-trainer experiment (12,168 players, 27,032 runs, latency controlled with Reflex), players hit about 15% more targets at 55 ms and about 24% more at 25 ms than at 85 ms (p << 0.001).

Evidence: Three claims merged (votes 3-0, 2-1 and 3-0). There is one peer-reviewed CHI paper and one vendor blog with a commercial interest in Reflex, but the direction of the effect agrees across them and with the peer-reviewed literature they cite. The '60%' only holds if measured from the floor of the 1-5 scale; the raw drop is 45%. The per-100 ms figures from earlier work are Liu & Claypool's paraphrases, and Friston et al.'s effect was non-linear. The NVIDIA data is from an uncontrolled crowd setting with estimated peripheral latency.

Sources: https://web.cs.wpi.edu/~claypool/papers/nav-chi-22/paper-draft.pdf ; https://developer.nvidia.com/blog/improving-player-performance-with-low-latency-as-evident-from-fps-aim-trainer-experiments/

## Refuted

- (1-2) In a controlled comparison of two versions of a first-person shooter (with vs. without HUD), removing non-diegetic elements such as the HUD increased immersion in expert players, via higher cognitive involvement and sense of control. — https://eprints.whiterose.ac.uk/id/eprint/130581/
- (0-3) Eye-tracking fixation duration was significantly longer during the non-immersive (non-diegetic) experience than the diegetic one, which the author reads as players spending more time making sense of the environment. — https://repository.rit.edu/theses/5755/

## Caveats

Coverage is the main limitation. No verified claims address menus, navigation and focus handling, switching between controller, touch and keyboard, onboarding and tutorials, game-feel techniques (input buffering windows, coyote time, hit-stop, screen shake, juice), or mobile/F2P shop, reward, ethical-monetisation and dark-pattern design. Those parts of the question are unanswered, and the gaps should not be read as evidence of no effect. What did survive is mostly convention: XAG and GAG thresholds largely mirror WCAG and broadcast subtitle practice rather than measured game studies. The empirical HUD evidence is FPS-only, comes from small lab samples (n=5 to 24, expert cells of 4-6), and includes borderline p-values. Two overreaching HUD claims were refuted. Two sources are unreviewed theses. The latency evidence pairs one peer-reviewed paper with a vendor blog. Time sensitivity: the XAG pages are living documents (checked at their 2026-11-13 version) and their numbers may be revised. The HUD studies date from 2009-2018 and the latency studies from 2022, though findings of this kind age slowly.

## Open questions

- What measured evidence (GDC postmortems, A/B tests, peer-reviewed studies) exists for game-feel techniques such as input buffer windows, coyote time and hit-stop duration, and for the latency at which players start to perceive a delay, as opposed to latency's effect on performance?
- Do the HUD findings (diegetic ammo, HUD health, expertise moderating immersion) hold outside FPS games, with larger samples, and with commercial lag compensation in place?
- What do platform certification requirements (rather than XAG 'should' guidance) and peer-reviewed research say about input-device switching, focus handling and onboarding retention?
- Which F2P monetisation patterns (loot boxes, premium currencies, timers) have empirical evidence of harm or regulatory findings against them, and what counts as ethical-design practice?

## Sources

- https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102 (primary, Accessibility standards (primary))
- https://learn.microsoft.com/en-us/gaming/accessibility/guidelines (primary, Accessibility standards (primary))
- https://gameaccessibilityguidelines.com/if-any-subtitles-captions-are-used-present-them-in-a-clear-easy-to-read-way/ (primary, Accessibility standards (primary))
- https://accessible.games/apx (primary, Accessibility standards (primary))
- https://www.yorku.ca/mack/ec2018.html (primary, HUD readability and diegetic UI (academic))
- https://publications.lib.chalmers.se/records/fulltext/111921.pdf (primary, HUD readability and diegetic UI (academic))
- https://discovery-pp.ucl.ac.uk/1470398/1/chip0179-iacovidesA.pdf (primary, HUD readability and diegetic UI (academic))
- https://eprints.whiterose.ac.uk/id/eprint/130581/ (primary, HUD readability and diegetic UI (academic))
- https://repository.rit.edu/theses/5755/ (primary, HUD readability and diegetic UI (academic))
- https://en.wikipedia.org/wiki/10-foot_user_interface (secondary, HUD readability and diegetic UI (academic))
- https://web.cs.wpi.edu/~claypool/papers/nav-chi-22/paper-draft.pdf (primary, Game feel, latency and responsiveness)
- https://developer.nvidia.com/blog/improving-player-performance-with-low-latency-as-evident-from-fps-aim-trainer-experiments/ (primary, Game feel, latency and responsiveness)
- https://epub.uni-regensburg.de/55003/1/schmid_halbhuber_latency_variation_2023.pdf (primary, Game feel, latency and responsiveness)
- https://devdocs.xbox.com/gaming/accessibility/xbox-accessibility-guidelines/112 (primary, Menus, controller focus and input switching (practitioner))
- https://developer.android.com/games/sdk/game-controller/recommended-practices (primary, Menus, controller focus and input switching (practitioner))
- https://learn.microsoft.com/windows/uwp/design/input/gamepad-and-remote-interactions (primary, Menus, controller focus and input switching (practitioner))
- https://gamedeveloper.com/design/the-5-golden-rules-of-input (blog, Menus, controller focus and input switching (practitioner))
- https://grail.cs.washington.edu/projects/game-abtesting/chi2012/chi2012.pdf (primary, Onboarding and FTUE)
- https://microsoft.com/en-us/research/wp-content/uploads/2016/02/First20Hour20-20CHIPlay20201420-20preprint2.pdf (primary, Onboarding and FTUE)
- https://gdcvault.com/play/1022951/contactUs (primary, Onboarding and FTUE)
- https://developer.apple.com/app-store/onboarding-for-games/ (primary, Onboarding and FTUE)
- https://create.roblox.com/docs/production/game-design/onboarding.md (primary, Onboarding and FTUE)
- https://gamedeveloper.com/design/video-inside-the-ux-of-onboarding-and-player-engagement (secondary, Onboarding and FTUE)
- https://arxiv.org/abs/2412.05039 (primary, Mobile F2P monetisation and dark patterns (skeptical))
- https://arxiv.org/abs/2511.17512 (primary, Mobile F2P monetisation and dark patterns (skeptical))
- https://pure.itu.dk/en/publications/breaking-ban-belgiums-ineffective-gambling-law-regulation-of-vide/ (primary, Mobile F2P monetisation and dark patterns (skeptical))
