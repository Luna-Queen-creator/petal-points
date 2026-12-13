# Petal Points changes

## Next update (on the `next-update` branch, not live yet)

- Open: Android's button bar at the bottom (back, home, recent apps) stays light when the app is in dark mode. The status bar at the top already follows the app. Chrome colours the bottom bar from one fixed colour in the app's manifest, so it can't switch between light and dark by itself. To decide: make it the dark plum (matches dark mode) or the hot pink (looks the same in both).

## 13 December 2026, second update

- New: optional repeat penalty for treats. Each time you redeem a treat again, its price goes up by a multiplier you choose (strength 1 to 10, the same curve as missed missions: 1.5× at 3, 2.5× at 6, 5× at 10). You choose how it goes away: all at once, or step by step (a set number of steps each new day, week or month, counted from the last price you paid). Example at strength 3: 250, 375, 562 points; with one step per day, it costs 375 the next day.
- Changed: points are always whole numbers. Anything that would have decimals, like a penalty or a raised price, is rounded down.

## 13 December 2026

- Fixed: after swiping a mission or treat to the left, a quick tap on Delete was ignored, so it took two taps to get the confirmation.
- Changed: the installed app keeps Android's status bar and back/home/recent buttons visible instead of hiding them, so the screen no longer jumps when you swipe them in. The status bar takes the app's background colour.
- New: Android's back button works inside the app. It closes an open dialog or panel first, then goes back to the Hub, then leaves the app.
