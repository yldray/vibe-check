# Mobile games — checks

For casual and puzzle games on any engine or stack (Unity, Godot, Flame, Capacitor, a canvas in a WebView): levels, lives, boosters, coins, rewarded ads. Read it together with `_common/checklist.md`. Break the game on purpose: most of these never show up when you play the way you designed it.

## P0

- [ ] `GAME-001` **P0** A damaged or half-written save never stops the game from opening. The loader checks every nested part it uses (each board piece, each undo step), not only the top level, and falls back to a fresh level while level number, stars and coins survive. One bad save that throws at startup is permanent: the player can only reinstall. Test: take a real mid-level save, change one field at a time to `null`, a string, `-1`, `{}` or delete it, start the game with each; it opens and plays every time
- [ ] `GAME-002` **P0** Every way a level can end leads somewhere: after win, loss, out of lives or no moves left, a screen appears with at least one working button. "Continue" on the level-complete screen works on every level, the last one included. Test: finish and lose levels, press back, background the app and reopen it during the end animation; never a frozen board with no window
- [ ] `GAME-003` **P0** Progress survives a kill at any moment: mid-level, during the win animation, while a reward is flying in. Test: force-stop the app (`adb shell am force-stop <package>`, or swipe it away) at those moments and reopen; level, coins, lives and boosters match what was shown, and nothing paid for or earned is missing

## P1

- [ ] `GAME-004` **P1** A reward is granted once per win, ad or claim. Test: double and triple tap Claim, Next and Watch; press undo or restart in the gap between the winning move and the result window; reopen the app on the result screen. Coins and boosters grow once
- [ ] `GAME-005` **P1** The gap between the last move and the result window accepts no input that changes the outcome: undo, boosters and board taps are off as soon as the state is won or lost, not when the window opens. Test: tap every button during that gap
- [ ] `GAME-006` **P1** Interruptions pause the game: phone call, alarm, notification shade, lock screen, app switcher. Timers and physics stop, the exact board is back afterwards ([Android core quality, `T-State_Preservation`](https://developer.android.com/docs/quality-guidelines/core-app-quality)). A "tap to continue" prompt really waits for the tap
- [ ] `GAME-007` **P1** A board with no legal move is detected, and the reshuffle or hint that follows always produces a legal move, also right after loading a saved board. Test: run a bot over every level from the generator and after each reshuffle; count boards with zero moves
- [ ] `GAME-008` **P1** Every generated level can be won without boosters. Test: a solver or bot plays each level in CI; a level it can never win fails the build
- [ ] `GAME-009` **P1** Moving the device clock doesn't break waiting. Clock back: the next life still arrives within one normal interval, not after the clock catches up. Clock forward, new time zone, midnight, leap day: no crash, no negative countdown, no lost streak from travelling. Offline games can't fully stop clock cheating; decide what it may give, and check anything with real value (league, purchases) on the server
- [ ] `GAME-010` **P1** Reaching an inventory cap keeps the cap. AI-written sanitizers replace an out-of-range number with the default, so a player with 1001 boosters reopens the game with 3. Clamp to the limit instead, and make every place that adds respect the same limit. Test: set each counter to its limit, earn one more, reopen
- [ ] `GAME-011` **P1** Rewarded ads, each outcome on a device with test ads: watched to the end → reward once; closed early → no reward, no penalty; no fill or offline → the button is hidden or says why; app sent to background mid-ad → the game returns to the same screen. The reward comes from the SDK's earned-reward callback, not from the ad-closed one
- [ ] `GAME-012` **P1** The game opens and plays in airplane mode from a cold start, and switching the network on and off mid-level changes nothing on the board
- [ ] `GAME-013` **P1** Storage full or blocked: play goes on and the player is told once that progress isn't being saved. Test: fill the storage, or make the write call throw, then play a level
- [ ] `GAME-014` **P1** Random input doesn't crash it. Test: Android `adb shell monkey -p <package> --throttle 50 -v 20000`, or a script that taps, drags, rotates, goes back and reloads for several minutes per game with a fixed seed; no crash, no frozen screen, no `NaN` or `undefined` on screen
- [ ] `GAME-015` **P1** Sound follows the platform: starting the game doesn't leave it playing over a call or another app's audio, and it goes silent in the background and with the mute setting on. Mute and volume choices survive a restart ([`T-Audio_Focus_Change`](https://developer.android.com/docs/quality-guidelines/core-app-quality))
- [ ] `GAME-016` **P1** "Restore purchases" always answers, also when there is nothing to restore; no button on any screen does nothing when tapped

## P2

- [ ] `GAME-017` **P2** Two fingers at once, a drag that leaves the board, and a drag interrupted by the system leave no piece stuck in the air or counted twice
- [ ] `GAME-018` **P2** Rotating, folding or resizing at least three times mid-level keeps the board, the score and tap positions right
- [ ] `GAME-019` **P2** Frame rate and temperature hold after 30 minutes on a low-end device, and the game uses almost no battery in the background (see `MOB-016`)
- [ ] `GAME-020` **P2** Booster labels, level names and prices fit their buttons in every language at the largest font size (see `MOB-029`)
