# Mobile patterns

Rules for free-to-play and mobile game screens: portrait layout, bottom navigation, currency bar, popups, badges, tutorial, shop and purchase, rewards, level results, energy, and the ethics rules.
Many layout conventions here have no written source and are labelled "(convention, unverified)"; check them against three genre peers before treating them as hard rules. The ethics rules (§12–§18) are firm.
Not covered here: touch target sizes, safe-area values, digit styling and reward animation timing.

## Contents

- §1 Primary actions low, status high
- §2 Bottom tab bar with the core loop in the centre
- §3 One currency bar, same order on every screen
- §4 One popup at a time, queued by priority
- §5 A badge always leads to something real
- §6 Badges propagate from item to tab
- §7 Teach by playing
- §8 One mechanic at a time, when it first matters
- §9 Forced tutorial steps point at the live widget
- §10 No ratings, permissions or purchases during onboarding
- §11 No starter offer before the player understands the game
- §12 Disclose odds before any randomised purchase
- §13 No purchase can fire by accident
- §14 A purchase button fires once
- §15 No fake urgency
- §16 Close button visible at once, decline text neutral
- §17 Purchased currency never expires; promotional pushes are opt-in
- §18 The fail screen does not sell first
- §19 Say what is missing and where to get it
- §20 Shop: price on the button
- §21 Grant the reward before the animation
- §22 Daily reward shows the whole cycle
- §23 Streak rules are stated before a reset
- §24 Battle pass as an aligned track
- §25 Level result: one dominant next step
- §26 Energy shows current, max and time to next
- §27 A paid continue says what it buys and what declining costs
- §28 Show real-money equivalents alongside virtual currency prices
- §29 Disclose randomized drop odds and avoid deceptive urgency timers

## §1 Primary actions low, status high
**Rule:** In portrait, place primary and frequent actions in the lower half of the screen and keep the top for read-only status.
**Why:** Thumbs do not grow with screens, so larger phones add unreachable area at the top. Thumb-zone maps are contested (the grip data is from 2013 and its author calls the classic diagram outdated), so use this as a default, not a fixed heat map.
**Check:** Read the anchors: the main action (Play, Claim, Continue) sits in the bottom third (convention, unverified); nothing tapped every session sits in a top corner.
**Wrong → Right:** A top navigation bar with the main action in the top-right corner → Play button in the bottom third, currencies and status along the top.
**Source:** https://gamedeveloper.com/design/how-to-design-for-thumbs-in-the-era-of-huge-screens (bottom-third placement unverified)

## §2 Bottom tab bar with the core loop in the centre
**Rule:** Use a bottom tab bar of 3 to 5 destinations (convention, unverified), each an icon plus a label, with the core loop tab (Home, Battle, Play) in the centre and emphasised, and a tab order that never changes.
**Why:** Players carry this model from one game to the next. A hidden menu or a row of equal text tabs makes them hunt for the play screen.
**Check:** Count the tabs and read their order on every screen: 3 to 5, same order, current tab clearly raised or enlarged, centre tab is the core loop. With an even number of destinations, add a real one (Settings, Profile) rather than a dummy, or accept the core loop off-centre and enlarge it. Tab labels stop growing at the game's smallest text size and stay on one line.
**Wrong → Right:** A hidden side menu, or 7 equal-weight text tabs → 5 icon-plus-label tabs, the centre one larger and leading to play.
**Source:** https://www.gameuidatabase.com (unverified; convention observed in reference screenshots)

## §3 One currency bar, same order on every screen
**Rule:** Show currencies in a persistent top bar as icon, amount and a "plus" button, in the same order on every screen, with the plus opening the matching shop section.
**Why:** Repeated components must appear in the same relative order across screens, or the player re-reads the bar each time. The icon-amount-plus layout is convention (unverified).
**Check:** Compare the bar on home, shop and upgrade screens: one shared component, identical order. Tap each plus; it opens the section that sells that currency.
**Wrong → Right:** "Coins: 1200" as plain text in a different place on each screen → one shared top bar: icon, 1200, plus button, in the same order everywhere.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112 (layout unverified)

## §4 One popup at a time, queued by priority
**Rule:** Route every popup through one queue that shows a single modal at a time, ordered by priority, with a cap on how many appear at login and rewards ahead of offers.
**Why:** Long chains of popups overwhelm players, and stacked modals pile up dimming layers and break the back action. Queue mechanics are convention (unverified).
**Check:** Read the code: popups are opened through one queue, not shown directly. Then trigger daily reward, offer and event news together; they appear one after another, each dismissible, the offer after the reward, with one dimming layer.
**Wrong → Right:** 3 overlapping dialogs, each with its own scrim, darkening the screen to black → 1 dialog at a time over 1 scrim, reward first, offer last.
**Source:** https://www.pocketgamer.biz/pgc-digital-how-to-enhance-the-first-time-user-experience (unverified; search snippet, page not read)

## §5 A badge always leads to something real
**Rule:** Show a notification dot only when it resolves to something claimable or genuinely new, clear it once the player has seen it, and never point one at a store offer that costs money.
**Why:** A dot that is always there might as well not be there; players learn to ignore every badge. A dot on a paid offer uses the reward signal to sell.
**Check:** Read the badge conditions: each is driven by data, none is static. Follow every badge from the tab to the leaf item; each ends at an action and disappears afterwards.
**Wrong → Right:** Static red dots drawn on every tab as decoration → a dot only on the tab that holds an unclaimed reward, gone after the claim.
**Source:** https://www.braze.com/resources/articles/beware-red-dot-badging ; https://reteno.com/blog/what-are-app-icon-badges-definition-tips-for-mobile-marketing (search snippets, pages not read)

## §6 Badges propagate from item to tab
**Rule:** Drive badges from one data-driven system that marks the item, its section and its tab together, and show a count only when the number matters.
**Why:** The player needs a trail to the source; a dot on the tab with nothing marked inside sends them searching. High counts cause notification fatigue. The propagation pattern is convention (unverified).
**Check:** Read the code: parent badges are computed from their children, not placed by hand. On screen: every badged tab contains a badged section and a badged item.
**Wrong → Right:** A dot on the tab but nothing marked inside → dot on the tab, the section and the exact item, all cleared by the same claim.
**Source:** https://www.braze.com/resources/articles/beware-red-dot-badging (search snippet; propagation pattern unverified)

## §7 Teach by playing
**Rule:** Make the tutorial a playable sequence, keep written instructions as optional reference, and let text prompts wait for the player.
**Why:** Players learn by doing, and a wall of text before the first input is skipped or drives them away. Prompts that advance on a timer are missed by slower readers.
**Check:** Read the first-session flow: the first input happens within seconds, no text screen must be read before playing, and prompts advance on player action, not a timer.
**Wrong → Right:** A "How to Play" wall of text or 5 carousel slides before the game → the first level starts at once and teaches the first move by having the player do it.
**Source:** https://developer.apple.com/design/human-interface-guidelines/designing-for-games ; https://gameaccessibilityguidelines.com/basic/

## §8 One mechanic at a time, when it first matters
**Rule:** Introduce each mechanic in context at the moment it first matters, one at a time.
**Why:** Working memory and attention are limited. Controls explained up front are forgotten before they are needed.
**Check:** The tutorial plan maps each mechanic to the level where it first appears; no step teaches more than one.
**Wrong → Right:** All controls explained on 1 overlay at the start → each mechanic taught in the level that first requires it.
**Source:** https://www.pocketgamer.biz/pgc-digital-how-to-enhance-the-first-time-user-experience (unverified; also recalled from Hodent, "The Gamer's Brain")

## §9 Forced tutorial steps point at the live widget
**Rule:** For a forced tutorial step, dim everything except the target, point at it with an animated hand anchored to the live widget, block other input, complete the step when the player performs the real action, and let returning players skip (convention, unverified).
**Why:** The spotlight removes doubt about what is tappable. A pointer at fixed coordinates misses the button on another aspect ratio and the player is stuck on a dimmed screen.
**Check:** Read the code: the pointer and cut-out take their position from the target widget at run time, not from stored coordinates. On screen: run the step on a tall phone and a tablet; the hand sits on the button on both.
**Wrong → Right:** An arrow image at fixed pixel coordinates that misses the button on other devices → a hand that reads the target widget's position every frame and follows it.
**Source:** No written source; practitioner convention (unverified)

## §10 No ratings, permissions or purchases during onboarding
**Rule:** Do not ask for a rating, a permission or a purchase during onboarding; ask for a permission at the moment it is needed and for a rating after the player has spent quality time or just won.
**Why:** A request before the player has any reason to say yes gets refused and drives players away.
**Check:** Read the first-session flow: it contains no rating prompt and no permission prompt unrelated to the current action.
**Wrong → Right:** Notification-permission dialog on first launch before any gameplay → permission requested when the player first turns on a feature that needs it.
**Source:** https://developer.apple.com/design/human-interface-guidelines/designing-for-games ; https://www.pocketgamer.biz/pgc-digital-how-to-enhance-the-first-time-user-experience (second source: search snippet, page not read)

## §11 No starter offer before the player understands the game
**Rule:** Show no time-limited starter offer before the player has completed the first level and understood the game.
**Why:** Timing is contested: one view puts the starter pack within roughly 3 to 5 sessions and keeps it available 3 to 5 days, another notes most purchases happen in the first 24 hours. Both agree it must come after the player has got to grips, so that is the safe floor.
**Check:** Read the offer trigger: it requires at least the first completed level. On screen: a fresh install shows no offer popup before then.
**Wrong → Right:** Offer modal as the first screen after install → offer first shown after the first completed level, or within roughly 3 to 5 sessions.
**Source:** https://android-developers.googleblog.com/2016/08/5-tips-to-help-you-improve-game-as-a-service-monetization.html ; https://www.pocketgamer.biz/best-practices-starter-bundles/ (search snippets, pages not read; contested)

## §12 Disclose odds before any randomised purchase
**Rule:** Put an odds button on the randomised-purchase screen itself, at most one tap from the buy button, listing the chance of receiving each type of item.
**Why:** Store policy requires that loot box odds be disclosed to customers prior to purchase. Without it the game can be rejected and the player is buying blind.
**Check:** Open every screen that sells a random result; an odds or info control is on that screen and opens the full odds list in one tap.
**Wrong → Right:** A "Summon x10" button with no odds link → the same button with an odds button beside it that opens the per-type chances.
**Source:** https://developer.apple.com/app-store/review/guidelines/ ; https://support.google.com/googleplay/android-developer/answer/9858738 (second source: search snippet)

## §13 No purchase can fire by accident
**Rule:** Require an explicit confirmation before any hard-currency or real-money spend, keep button positions stable between screens, and never swap the confirm and cancel positions.
**Why:** A regulator ordered 245 million USD in refunds over interfaces that tricked players into unintended purchases, and requires explicit consent before charging. A purchase the player did not mean to make destroys trust.
**Check:** Read every spend call: it sits behind a confirm step. On screen: no single tap from a non-shop screen spends hard currency, and no purchase button appears where a "continue" button just was.
**Wrong → Right:** "Revive for 50 gems" placed exactly where "Retry" sits on the previous screen → Retry stays in its position; the revive is a separate, smaller button with a confirm step.
**Source:** https://www.npr.org/2022/12/19/1144119348/fortnite-epic-games-ftc-child-privacy-dark-patterns-deceptive-design (search snippet, page not read)

## §14 A purchase button fires once
**Rule:** Disable a purchase button from the moment it is pressed until the result returns, including while its screen is fading out.
**Why:** A button still live during a transition fires twice when the player mashes, and the player is charged twice (convention, unverified).
**Check:** Read the handler: the first press sets a busy state that blocks further presses. On screen: mash confirm through the purchase flow; exactly one purchase is made.
**Wrong → Right:** Buttons clickable during fade-out, firing twice → button locked on first press, 1 transaction, unlocked only when the result arrives.
**Source:** No written source; practitioner convention (unverified)

## §15 No fake urgency
**Rule:** Back every offer countdown with server data so it shows a real deadline and never restarts when the player returns.
**Why:** A timer that resets each visit is a lie the player soon notices, and interstitials must not manipulate or trick users into tapping.
**Check:** Read where the timer's end time comes from: a server value, not "now plus a duration" set when the popup opens. On screen: close and reopen the offer; the remaining time has gone down.
**Wrong → Right:** A timer that restarts each visit → a countdown to a fixed server end time, the offer removed when it reaches zero.
**Source:** https://developer.apple.com/app-store/review/guidelines/ ; https://www.darkpattern.games (taxonomy unverified)

## §16 Close button visible at once, decline text neutral
**Rule:** Show the close button of every offer and interstitial immediately, at full size, and word the decline option neutrally.
**Why:** A hidden or delayed close button and shaming decline text push the player into a tap they did not choose, which store policy forbids.
**Check:** Read the popup: the close control has no appear delay and no reduced size. Read the decline copy: it states the action only.
**Wrong → Right:** "No thanks, I hate saving money" with a close button that appears late → "No thanks" and a close button present from the first frame.
**Source:** https://developer.apple.com/app-store/review/guidelines/ ; https://www.darkpattern.games (taxonomy unverified)

## §17 Purchased currency never expires; promotional pushes are opt-in
**Rule:** Never expire currency the player bought, and send promotional push notifications only after explicit opt-in, with an opt-out in settings.
**Why:** Store policy states purchased currencies may not expire and promotional pushes need explicit opt-in and an opt-out. Breaking either takes away something the player paid for or agreed to.
**Check:** Read the economy data: no expiry date on purchased currency. Read the settings: a promotional-notification toggle exists and defaults to off until the player agrees.
**Wrong → Right:** Purchased gems removed at the end of an event; promotional pushes on by default → gems kept indefinitely; pushes off until the player opts in.
**Source:** https://developer.apple.com/app-store/review/guidelines/

## §18 The fail screen does not sell first
**Rule:** Never make a purchase the visually dominant button on a fail screen.
**Why:** The player's intent after failing is to retry. Putting a paid option in the primary position exploits the moment and invites accidental spends (see §13).
**Check:** On the fail screen, the largest, most prominent button is Retry; any paid continue is smaller and placed elsewhere.
**Wrong → Right:** A large "Revive for 50 gems" above a small Retry → a large Retry, with the paid revive as a secondary button.
**Source:** No written source; practitioner convention (unverified); see https://www.npr.org/2022/12/19/1144119348/fortnite-epic-games-ftc-child-privacy-dark-patterns-deceptive-design

## §19 Say what is missing and where to get it
**Rule:** When the player cannot afford something, show the missing amount and one button that leads straight to its source.
**Why:** A bare "Not enough" leaves a willing player at a dead end with no route forward.
**Check:** Tap an unaffordable item: the response states the shortfall as a number and offers a single button to the relevant shop section or earning source.
**Wrong → Right:** A dead disabled button with no explanation, or a system-style alert saying "Not enough" → a panel stating the missing amount with one button to the source.
**Source:** https://gamedeveloper.com/business/south-park-phone-destroyer-s-missed-monetization-optimization (search snippet, page not read)

## §20 Shop: price on the button
**Rule:** Group shop items by purpose, print the price on the buy button itself, mark the best value with a ribbon, show real-money prices in the player's locale, and compute any bonus percentage against a stated baseline (convention, unverified).
**Why:** The buy button is the price tag in major free-to-play shops; any ambiguity at purchase time is where regulators look.
**Check:** Read the shop data: every purchasable has a price bound to its button and every bonus names its baseline. On screen: no button says only "Buy".
**Wrong → Right:** Web-shop cards with an "Add to cart" button → a buy button showing the localised price, a ribbon on the best-value pack, items grouped by purpose.
**Source:** No written source; practitioner convention (unverified)

## §21 Grant the reward before the animation
**Rule:** Add a claimed reward to the saved balance at the moment of the claim, before any animation plays, and make the displayed value equal the true value when the animation ends (convention, unverified).
**Why:** If the grant waits for the animation, a crash or a closed app mid-animation loses the reward.
**Check:** Read the claim handler: the balance is written and saved first, the animation only changes the display. Kill the app mid-animation and relaunch; the reward is there.
**Wrong → Right:** Balance updated when the last flying coin lands → balance saved on claim; the counter display catches up when the animation finishes or is skipped.
**Source:** No written source; practitioner convention (unverified)

## §22 Daily reward shows the whole cycle
**Rule:** Show every day of the daily reward cycle at once, mark today, make the best day visibly special, distinguish claimed, today and future by more than colour, and claim with one tap.
**Why:** Players need to see what is coming to care about returning. Strong rewards early (days 2 to 5) make a reset feel survivable. The 7-day row with a big day 7 is convention (unverified); the cited article describes 5-day cycles.
**Check:** Read the screen: all days are laid out together and each has one of three states with its own icon or mark. One tap claims today.
**Wrong → Right:** A single "Claim daily reward" button with no calendar → the full cycle visible, today highlighted, claimed days ticked, strong rewards on days 2 to 5.
**Source:** https://www.gamedeveloper.com/business/the-science-craft-of-designing-daily-rewards-and-why-ftp-games-need-them (7-day layout unverified)

## §23 Streak rules are stated before a reset
**Rule:** Prefer cumulative or forgiving streaks, and if a streak can reset, state the missed-day behaviour on the screen before it happens.
**Why:** A consecutive-day streak that resets is experienced as punishment; a cumulative total does not reset. A silent reset feels like the game took something away.
**Check:** Read the daily reward screen: the missed-day rule is written on it.
**Wrong → Right:** Silent reset to day 1 → a cumulative count that never resets, or a visible line stating what a missed day costs.
**Source:** https://www.gamedeveloper.com/business/the-science-craft-of-designing-daily-rewards-and-why-ftp-games-need-them

## §24 Battle pass as an aligned track
**Rule:** Lay the battle pass out as a level track (horizontal rows, or vertical lanes mirrored around one central spine) with free and premium rewards aligned per level, pinned lane labels, a current-progress marker, badges on claimable nodes, a "Claim all" button, premium rewards visible but marked with a lock icon, tier numbers visible in every state, and a buy button that shows its price and differs from the claim button in both colour and shape (layout is convention, unverified).
**Why:** Players know this layout and read progress from it at a glance. A locked reward shown only by greying is not clearly locked; it needs a second sign.
**Check:** Scroll the track: lane labels stay pinned, each level's free and premium nodes line up, claimable nodes are badged, locked nodes carry a lock icon, every node still shows its tier number once reached, and the buy button shows a price and does not share the claim button's colour and shape.
**Wrong → Right:** A vertical plain list reading "Level 3: 100 coins" → a track with 2 aligned lanes, lock icons on premium nodes, "Claim all" present, and a gold "Unlock pass · $4.99" banner button distinct from the green "Claim" pills.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 (layout unverified); https://www.behance.net/gallery/242385587/Cosmic-Seasonal-Pass-Mobile-Game-UI-Design (vertical mirrored lanes observed)

## §25 Level result: one dominant next step
**Rule:** Order a level-complete screen as result, then rewards, then one dominant "Next" button; lead a fail screen with Retry; keep secondary actions (home, share) smaller (convention, unverified).
**Why:** The player's next intent is almost always continue or retry. Equal buttons make them stop and read; a bare "Game Over" strands them.
**Check:** Count visually dominant buttons on each result screen: exactly one. Squint; the eye lands on it first.
**Wrong → Right:** 3 equal buttons in a row, or "Game Over" text and nothing else → result, rewards, 1 large Next (or Retry) button, smaller home and share buttons.
**Source:** No written source; practitioner convention (unverified)

## §26 Energy shows current, max and time to next
**Rule:** Show energy as current/max with the time to the next unit, show the full-refill time on tap, and compute the timer from stored timestamps so it stays correct across app resume (convention, unverified).
**Why:** A timer the player cannot see feels arbitrary; a visible countdown lets them plan. A timer counted per frame drifts or sticks after the app is backgrounded.
**Check:** Read the timer: remaining time is derived from a saved timestamp, not decremented each frame. Background the app and resume; the timer is correct and never shows a negative value or sticks at "00:00".
**Wrong → Right:** "Energy: 3" with no timer → current/max with a countdown to the next unit; tap shows time to full.
**Source:** No written source; practitioner convention (unverified)

## §27 A paid continue says what it buys and what declining costs
**Rule:** A revive or continue offer names what the payment gives (for example "+5 moves"), shows the price on the button and the wallet on screen, shows what declining costs as an after-state (lives 5 → 4, streak lost), has no countdown, and offers the decline as a text button within thumb reach, not only as a close icon.
**Why:** Without the gain the player cannot judge the price; without the after-state the loss is vague. A corner close icon as the only way out is the hardest target on the screen and reads as "back", not "give up", which pushes the paid tap. An observed revive screen got the price, wallet and no-countdown right and still failed on these points.
**Check:** Open the offer: the paid button names its gain and price; the wallet is visible; the cost of declining is shown with numbers; no timer runs; a text button such as "Give up" sits in the lower half of the screen, at least the touch minimum tall, styled quieter than the paid button; default focus is not on the paid button (see hierarchy-actions §19).
**Wrong → Right:** "Continue? You will lose 1 life!" with a big "Play On 900" button and only a red X in the top corner, next to a lives counter reading "5 Full" → "Out of moves. +5 moves for 900, or give up and lose 1 life (5 → 4)", with a full-width "Give up" text button under the paid button.
**Source:** https://www.behance.net/gallery/254472051/Revive-Level-Complete-LiveOps-In-Game-UI (observed, convention unverified); see also §15, §16 and §18

## §28 Show real-money equivalents alongside virtual currency prices
**Rule:** Whenever an item or bundle is priced in purchasable virtual currency, display its clear real-world money equivalent (in the player's local currency) beside the virtual price, and avoid forcing mismatched currency bundle sizes that hide true cost or leave stranded remainders.
**Why:** Multi-layer virtual currency conversions obscure what an item actually costs and are actively enforced against under the EU CPC Network's 2025 Key Principles on In-Game Virtual Currencies.
**Check:** Inspect every shop item priced in bought virtual currency; its real-money cost equivalent is visible before confirm, and pack denominations align cleanly with common item prices.
**Wrong → Right:** A skin priced at "1,350 Gems" when packs sell only 1,000 or 2,200 Gems with no local-currency reference → "1,350 Gems (≈ €9.99)" with transparent pack pricing and direct purchase option.
**Source:** https://commission.europa.eu/news-and-media/news/european-commission-hosts-stakeholders-talks-application-cpc-networks-key-principles-games-virtual-2025-06-03_en

## §29 Disclose randomized drop odds and avoid deceptive urgency timers
**Rule:** Display exact drop-rate probabilities before any randomized purchase (gacha, chest, loot pack) within one tap of the Buy button, and never attach fake countdown timers to persistent or routinely rotating offers.
**Why:** Hidden odds and artificial scarcity countdowns exploit players, erode long-term trust, and violate app-store guidelines and European consumer protection rules.
**Check:** Inspect all randomized offers and timed banners; every random pack links or displays explicit percentages before purchase, and every countdown timer reflects a real, enforced expiry.
**Wrong → Right:** "90% OFF — 02:59 left!" resetting every session on a mystery chest with hidden odds → clear probability table ("Epic 12%, Rare 38%, Common 50%") and honest non-repeating expiry dates.
**Source:** https://commission.europa.eu/news-and-media/news/european-commission-hosts-stakeholders-talks-application-cpc-networks-key-principles-games-virtual-2025-06-03_en ; https://arxiv.org/abs/2412.05039
