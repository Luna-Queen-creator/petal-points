# Petal Points changes

## Next update (on the `next-update` branch, not live yet)

- New: treat timers. In a treat's editor, give it a timer in minutes, for example 60 for gaming. Redeeming it starts a countdown, shown on the Hub, on the treat's tile and on its page, so you don't have to track the time yourself.
- New: Pause keeps what's left for later, and Start picks it up again. Saved time stays until you use it.
- New: when time's up, the countdown keeps going into overtime. Stop it whenever you notice: the overtime comes off the next time you redeem the treat (owe 15 min, redeem an hour, get 45 min). Under half a minute either way counts as nothing.
- New: while the app is open, it rings, buzzes and shows a toast once when a timer reaches zero. It can't ring while the app is closed, but the countdown stays right either way.
- New: a treat ban also stops you from starting saved time. A timer that's already running keeps going.
- New: undoing a redeem also takes its time back off the timer. In editor mode, a treat's page can reset its timer to zero.
- New: reward wheels can give treat time. A "Treat time" slice adds minutes to a treat's timer, for example 30 min of gaming, to start whenever you like. If you owe overtime, the won time pays that back first.
- New: a Profile page. The button at the top right (where the gear was) opens it. It has About you (name, what to refer to you as, goals, likes, never suggest, about you), Your AI (its name, personality and how it treats you), the weather, and the app's settings and backup. Changing these needs no editor mode.
- New: NovelAI settings on the Profile page. The token stays on this phone only: it's never synced and never in a backup. "Save and check" tests the connection, lists your models and picks Xialong. There's also the longest answer (600 tokens to start), how much history each AI gets, and the AI limits table, which only changes in editor mode.
- New: "Shared start" shows the text every AI prompt will begin with, built from your profile, your AI and your lists. Nothing about you or the AI's behaviour is fixed in the app. You can copy it into Petal Lab to try it.
- New: a debug log on the Profile page. Every connection check is in it now, and every AI request will be later. Only this phone keeps it, the newest 100 entries.
- New: weather from Open-Meteo, turned on with "Use my location". Only your location rounded to about 10 km is sent, at most once an hour, and the weather shows in the same words as the clothing tags, for example "4 °C, cold, cloudy". It credits Open-Meteo.
- New: a Wardrobe in the Inventory tab (Items | Wardrobe). Clothes have a type (Under-top, Over-top, Jacket, Legwear, Full body, Underwear, Socks, Shoes, Hat, Accessories, Sleepwear), a description, and weather and style tags. You can add your own tags.
- New: laundry. "Worn" counts a wear, and "Wear an outfit" counts several at once. After the wears its type allows (socks and underwear 1, under-tops 4, legwear 7, jackets 30), a piece goes into the laundry basket until you tap Washed or "Wash all". You can also put anything in the laundry by hand. The numbers and the tag lists are in "Laundry and tags". New clothes show New for their first 3 wears, and wears and washes can be undone from the toast.
- New: a wardrobe summary that every AI will get instead of the whole wardrobe. You write it yourself for now, and it says when your clothes have changed since.
- New: the AI features, built on one request engine. Every request starts with your tap, and only one runs at a time. The answer stays hidden until it's finished at ***. If it gets cut off, Continue (another tap) asks for the rest. Errors say what went wrong and offer Try again. Each request and answer goes into the debug log.
- New: chat. "Chat with Petal" on the Hub opens it (the button uses your AI's name). It knows your profile, your lists and the scratch pad, and it's talk only: it can't change points or lists. End chat lets the AI rewrite the scratch pad ("Updating notes…"). The newest chats stay on this phone under "Earlier chats", and very long chats leave their oldest messages out of the prompt.
- New: the scratch pad. The AIs leave each other notes about what they decided and why. In editor mode it's under Scratch pad on the Profile page, where you can fix it or go back to an earlier version. When it reaches 30 notes, the Hub offers a one-tap tidy-up down to 20.
- New: weekly AI wheels. They start from the pop-up when a new week begins, or from "This week's AI wheels" in the Wheels tab. You can add a note about your week. The AI designs a reward and a penalty wheel. Every number is pulled inside your AI limits, and lines the app can't use are shown as left out. The preview shows the chances and the average. Take them, ask again or keep last week's. Taking them updates the two AI wheels and can attach them to missions that have no wheels yet. Next week's AI gets this week's Idea lines and slices.
- New: the outfit planner, from "✨ Plan an outfit" in the Wardrobe or from a pop-up event. The AI first asks for clothes by tags. The app answers with your clean clothes that have any of those weather tags, or no weather tags at all, all in one list by type, including socks and underwear. After your Continue tap, the AI picks. Taking the outfit counts a wear for exactly what it picked, adds it to the outfit history, and keeps the AI's reasoning as a note. The app never picks clothes by itself.
- New: "Ask" on the wardrobe summary lets the AI write it from your clothes.
- New: mission and treat ideas in editor mode ("Mission ideas" and "Treat ideas" at the top of those tabs). The AI describes three; the app works out the numbers: points from minutes × effort, and a treat's price from its size × temptation (harmless ×1, tempting ×2, naughty ×3, forbidden ×5). Small, medium and big count as 15, 30 and 60. Each idea opens in the usual editor, with the AI wheels attached to new missions.
- New: pop-up events on the Profile page. Pick an AI, when it comes up (a time on chosen days, some minutes before a mission, or the first open of a new week) and its question. Each shows as a card on the Hub until you tap Ask or Not now, or until it comes up again. The weekly wheels event is there to start with.
- New, separate from the app: a test copy at `/petal-points/test/` with its own data, marked "Test copy". "Copy my real data" on its Profile page brings your real data in, one way only.
- Petal Lab: the wheels test is now version 5. It has a rule against anything on the Never suggest list, a real penalty slice on every penalty wheel, holiday weeks that make penalty tasks shorter but not nicer, a new TIME tag for treat time, and no notes. Instead it gets last week's two Idea lines.
- Fixed: the outfit planner could make up clothes. After the search, the AI sometimes kept writing more clothes in the style of the list before it picked, and it could write a list of its own instead of waiting for the app's. Now the app closes its list with END OF LIST and starts the WEAR tag itself, so the AI goes straight to picking. The AI also stops right after its search, and anything it writes after a search is dropped and replaced by your real clothes. The example in the prompt shows the same steps.
- Fixed: the outfit planner's reasoning line was never shown or saved. It now shows above the outfit and goes into the outfit history.
- Changed: the debug log now keeps exactly what was sent for every part of an answer, not just the first, including the end of long prompts. When the app adds something before a part (like the search results), that shows on its own as "What the app added". Each box has a label, and Copy puts the whole entry on your clipboard. The newest 10 entries keep everything; older ones keep the start and end of what was sent, so the log stays small.

## 18 December 2026

- Fixed: opening another page on the same site (like the new lab test page) could replace the app's offline copy, so without internet the app would open as that page. The offline helper now only keeps the app itself.
- New, separate from the app: Petal Lab at `/petal-points/lab/`, a small test page for the NovelAI connection. It checks your token, lists your models with their details, counts tokens, sends a test prompt (completion or chat style, with optional settings like top_p, min_p or a seed) with a Continue button, and copies a report. It never touches your points.

## 16 December 2026

- New: a Wheels tab with reward wheels and penalty wheels. Exchange moved into the Hub (the Exchange button on your points card, with a "← Hub" link back).
- New: reward wheels you spin yourself, free with a limit (for example once a day) or for a points price. Slices can be points, a reward ("Sushi for up to 15 €"), a task or a treat ban. Every slice has a weight; the editor shows each slice's chance in % and what a spin gives on average, with a live preview of the wheel.
- New: a reward with a money value becomes a voucher in your inventory. When you buy the thing, log the expense with the voucher: it shows in your history, but only what costs more than the voucher comes off your money.
- New: penalty wheels. In a mission's editor you pick a penalty wheel; when the mission is missed, there's a set chance that the wheel spins instead of the normal penalty. Slices can be a fixed amount of points (plus or minus), a multiple of the penalty (0× "off the hook" up to 10×), a task or a treat ban.
- New: missions can also pick a reward wheel: finishing one gives a bonus spin at a set chance, on top of its points. Undoing the mission takes back a bonus spin that wasn't spun yet. Must-dos give no points, so they don't get bonus spins.
- New: the two chances (penalty wheel and reward wheel, 5% each to start) are in Settings and can only be changed in editor mode.
- New: wheel tasks work the same on both kinds of wheel: a text, the hours you have, and points if you do it in time. On penalty wheels, a task can also cost a multiple of the penalty if it isn't done. Tasks show on the Hub, the Missions tab and the Wheels tab with a countdown and a Done button.
- New: a treat ban blocks redeeming treats for the hours the slice says.
- New: a wheel pops up with the reason (for example "Shower: only 0 of 1 on Tue"), and you spin it yourself. A wheel you haven't spun waits on the Hub. The result counts as soon as you spin, and there's no undo or re-spin. In editor mode, a test spin shows a result without changing anything.
- New: "Add examples" on the empty Wheels tab adds "Daily luck" (a free reward wheel, once a day) and "Fate" (a penalty wheel) to start from.

## 14 December 2026, third update

- New: "Must do" missions for things that simply have to happen, like showering or feeding the cat. They give no points; instead they have to be done at least N times a day, week or month, and if a day (week, month) ends with fewer, you lose the points you set, once or for each missing time. Counting starts with the first full day (week, month) after you set it up.
- New: a must-do can count other missions instead of being marked itself, for example "Workout at least 2× a week" counting every Leg workout or Core workout (and follow-ups that replace them). Those missions show what they count toward, and completing them says how far along it is.
- New: must-dos that still need doing show up on the Hub with how many are done and how long is left.

## 14 December 2026, second update

- New: "Work it out from time and effort" in the mission and treat editors. Put in the minutes and how hard it is (Easy ×1, Normal ×2, Hard ×3, Very hard ×5), and Use fills in the points or the cost. For treats, it's how much work they're worth; fun time like gaming at Easy is 1 point a minute. The details then show how it was priced (for example "40 min × 3 (hard)"), as long as you don't change the number by hand.
- New: follow-up missions, like levels. In the mission editor, "Locked until earned" keeps a mission hidden until other missions are done often enough (times already done count too), optionally only while their streaks are going. When it unlocks you get a little celebration, and it either joins as an extra or takes the old mission's place. Replaced missions vanish from normal use without being deleted; editor mode shows them all in a Locked section.
- New: a follow-up can have a start deadline ("start it within 5 days"): if it isn't started in time you lose the points you set and/or it locks again. It can also lock again when its own streak breaks, or (when added as an extra) when the old mission's streak breaks. Once it locks again it takes the full count again to unlock, and a replaced mission comes back.
- New: hidden missions can't fail or remind, and their streak pauses until they come back. The old mission's details hint at what it unlocks ("Something new at 40 times, 32 so far") without giving it away. In editor mode, a follow-up's details can unlock it or lock it again by hand, and undoing the completion that unlocked something locks it again.
- New: an Inventory tab. When you log an expense, "Add to inventory" puts what you bought there: a new item with its icon and how many, or more of one you already have. "Used up when used" items (drinks, snacks) go down by one each time and disappear after the last one; others stay. Used-up items are remembered, so buying them again brings back their icon and settings.
- New: items can be used, thrown away (no editor mode needed) and bought again ("Bought more" logs the expense and adds to the count). Groups work like for missions and treats. Adding items without buying them, and changing their settings, happens in editor mode.
- New: items can earn points when used, with a limit like missions (for example vitamins +5 once a day); used more often, they still work but give nothing extra.
- New: running low and a shopping list. Set the number at which an item goes on the shopping list; "Bought" there logs the purchase.
- New: item boosts. An item can give a boost for a number of hours when used; in a mission's editor you pick which items boost it and by how many percent (for example coffee +20%). While a boost is on, the mission pays more, and the mission list, the Hub and the inventory show it.

## 14 December 2026

- New: the repeat penalty can step down after every N days, weeks or months instead of each new one. Until then, each redeem keeps raising the price. Example for a treat you can redeem once a month, at strength 5, 1 step down for every 2 months: January 100, February 211, March 447; skip April and May costs 211 again. Existing treats keep stepping down each new day, week or month as before.
- New: the treat editor warns when a limit means the price can never go up (for example once a month with a step down each new month) and says what to set instead.
- New: streaks can ask for a number of times per day, week or month: "A week counts when you do it at least 3 times". The step up comes with the 3rd time, and a week with fewer counts as skipped. The mission list and details show how far along this week is (for example 1 of 3). Existing streaks keep counting a single time, as before.
- New: the mission editor warns when a mission can never be done that often (for example limited to once a day while a day needs 2 times).

## 13 December 2026, fourth update

- New: streaks can count in days, weeks or months. In weeks, doing it more than once in the same week (Monday to Sunday) counts once, and any day of the next week keeps it going. Months work the same way with calendar months.
- New: you choose how often the streak steps up: after every 1, 2, 3 … days (or weeks, months) in a row. Example with 3: 10, 10, 10, 15, 15, 15, 22 points. Existing streaks keep working as before (every day in a row, one step up).
- New: the mission editor sums up the streak settings in one or two plain sentences, and warns when the mission's schedule can never keep the streak going (for example a weekly mission with a daily streak).
- New: a mission's details show how many days (weeks, months) in a row you're at and when the next step up comes if you keep it going. The mission list shows the run too.
- New: in editor mode, missions marked done and treats you redeemed can be undone. Use the undo button next to them in Activity on the Hub, or "Undo the last time" in the mission's or treat's details. The points go back, a daily or weekly limit opens up again, and for the most recent one the streak or the repeat price goes back to what it was. If a scheduled mission's time is already over, undoing it counts it as missed (the confirmation says so first).

## 13 December 2026, third update

- Fixed: after a quick swipe, tapping Delete sometimes still needed a second tap. Delete now reacts as soon as your finger lifts, and the confirmation ignores that same tap, so it can't confirm by accident.
- Changed: Android's button bar at the bottom (back, home, recent apps) is now dark plum, so it matches dark mode. Chrome takes that colour from the app's manifest, which only holds one colour, so it stays dark plum in light mode too.
- New: groups for missions and treats. Pick a group (or make a new one) when you create or edit a mission or treat. Groups are listed first as folders you can open and close, and everything without a group comes after them. In editor mode, the pencil on a group renames it, changes its icon or deletes it (its missions or treats stay, just without a group).
- New: optional streak bonus for missions, for anytime, scheduled and fail-able missions alike. Doing a mission again within a set number of days of the last time raises its reward one step (strength 1 to 10, the same curve as everywhere else: 1.5× at 3), up to a top step you choose. If you don't do it for a set number of days, the bonus stays, steps down, or resets. Doing it more than once on the same day keeps the same step. The penalty for a missed mission still uses its normal points.

## 13 December 2026, second update

- New: optional repeat penalty for treats. Each time you redeem a treat again, its price goes up by a multiplier you choose (strength 1 to 10, the same curve as missed missions: 1.5× at 3, 2.5× at 6, 5× at 10). You choose how it goes away: all at once, or step by step (a set number of steps each new day, week or month, counted from the last price you paid). Example at strength 3: 250, 375, 562 points; with one step per day, it costs 375 the next day.
- Changed: points are always whole numbers. Anything that would have decimals, like a penalty or a raised price, is rounded down.

## 13 December 2026

- Fixed: after swiping a mission or treat to the left, a quick tap on Delete was ignored, so it took two taps to get the confirmation.
- Changed: the installed app keeps Android's status bar and back/home/recent buttons visible instead of hiding them, so the screen no longer jumps when you swipe them in. The status bar takes the app's background colour.
- New: Android's back button works inside the app. It closes an open dialog or panel first, then goes back to the Hub, then leaves the app.
