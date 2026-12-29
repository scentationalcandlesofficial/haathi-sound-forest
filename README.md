# Haathi's Sound Forest

A phonics, maths and writing game for children aged 3 to 7, made India-first.

**Play:** open the GitHub Pages link on any phone or tablet. On Android Chrome, use "Add to Home screen" to install it like an app. It then works offline too.

## What's inside
- Journey map with chapters planned by an on-device learning engine (about 20 skills, each with levels).
- Letters (22 games): sounds, picture-letter matching, rhymes, word building, memory pairs, letter fishing, moles, river stones and more.
- Writing extras: letter families (curly, ladder, robot, zigzag), picture to first letter, copy a word (5+), copy a sentence (6+), rangoli/sand/chalkboard writing.
- Maths extras: number line, even and odd (6+), equal groups for tables of 2, 5 and 10 (7), picture graphs, days and months (6+).
- Rewards: a sticker after every game (40 to collect), days-played streak, and Haathi's wardrobe that unlocks with days played. Movement breaks after every 3 games (can be turned off).
- Voice: English by default with some Hindi praise. Grown-ups can set Hindi narration section by section (stories, Haathi's instructions, picture cards and facts, maths and numbers, riddles and quizzes). Each section's Hindi clips are a separate file in `hi/`, loaded only when that section is set to Hindi. Letters, phonics and English words always stay in English.
- Picture Cards corner: 18 decks of flash cards (fruits, vegetables, Indian food, vehicles, animals, birds and more), each with Picture cards, Find the card, Memory cards and, for animals and birds, Whose voice?
- Bedtime Stories: 54 narrated picture-book stories: Ramayana (10 episodes, following Valmiki), Mahabharata (10 episodes, following Vyasa), Bhagavad Gita (6 lessons, each with its Sanskrit shloka and meaning), Puranas and folk (with sources shown), Panchatantra, Aesop, folk, Feelings, Clever and funny, Sleepy; for age 3+ and 5+, a drawn picture on every page, words lit up as they are read, night mode, 'I'll read' mode (no sound) and Lights off (audio only). Story audio (stories/audio, about 16 MB) downloads only when a story is opened, then works offline. Story time does not count towards the game time limit.
- Reading (11 games, ages 6 to 7, or 5 when letters are strong): read and match, picture to word, jumbled words, fill the gap, listen and spell, sight words, finish the sentence, mini crossword, word search, rhyming words, sh/ch/th. Words grow from 3 to 5 letters as the child improves. At 6+ the Letters corner becomes Reading.
- Discover at 6+: the picture topics for little ones (fruits, vegetables, animals, colours and so on) are hidden and replaced by science and knowledge quizzes: How Plants Work, Inside My Body, Solid/Liquid/Gas, Space and Planets, Water Cycle, Food Groups, Animal Science, India Quiz, Our World.
- Maths (32 games): counting to 30, number order, countdown, drum beats, more/fewer, bigger/smaller, before/after, skip counting, number line, adding, taking away, doubles, number bonds, make 10, sharing, coins and shopping, shapes, patterns, sorting, size, weight, length, position.
- Writing (20 games): 12 pre-writing patterns, straight lines, road maze, colouring, tracing pictures, drawing with shapes, finish the picture, dot-to-dot, small and capital letters, numbers 0-30, rainbow writing, copying, write what you hear, count and write, join the pairs, own name, words, magic slate.
- Grown-ups area: progress, skill levels, why each chapter was chosen, Sound Studio for recording real letter sounds, reviewer feedback form (sends via WhatsApp).

## Privacy
No accounts, no ads, no tracking. Progress and recordings stay on the device. Nothing is sent anywhere unless a parent chooses to send feedback.

## Files
- `index.html`: page and styles
- `app.js`: game logic and learning engine
- `clips.js`: built-in voice lines (computer voice, sentences and numbers only)
- `hi/clips-hi-*.js`: Hindi voice lines, one file per section; `stories/pilot-hi.js` and `stories/audio-hi/`: Hindi stories; `riddles/audio-hi/`: Hindi riddles
- `tools/hindi/`: the Hindi text (one JSON per part), the voice script and the bundler, so the Hindi can be rebuilt or corrected
- `sw.js`, `manifest.json`: offline support and home-screen install

## How the game improves from families' feedback
1. **On each phone:** after every game the child taps a face (loved it / okay / not keen). Liked games come up more often, disliked ones less, but weak skills always get practice. Parents' star ratings also tune the mix.
2. **Across all families (only with parent consent):** if a parent ticks "share anonymous play data", the app sends age, minutes, skill scores, likes and feedback (no names, photos or recordings) to a private Google Sheet via `tools/feedback-sheet.gs`.
3. **Updates:** the sheet is reviewed and `config.json` is updated. `weights` nudge how often each game appears for everyone (1 = normal, 1.3 = more, 0.7 = less), and `notes` tell parents what changed. Bigger fixes go into `app.js`. Every phone picks up changes the next time the game is opened online.

## Age settings (3 to 7)
Every corner has Easy, Medium and Hard tabs. Age only picks the starting tab (3-4 Easy, 5 Medium, 6-7 Hard); the child or a grown-up can switch any time, and after 6 of 8 three-star games in a mode Haathi offers the next one. The daily map follows the chosen modes, with an occasional easier review game.

Starting levels inside each game are set from the child's age, then adapt during play: 2 right in a row makes the next question a little harder, a miss makes it a little easier (never more than one level below where the game started). Each map stop uses the child's current level when it starts. Modes move automatically: up after 6 of the last 8 games get 3 stars, down after 3 of the last 5 get 1 star. The reward screen and Grown-ups ('How your child is doing') show every change, and auto-move can be turned off.
- Maths follows the Head Start Early Learning Outcomes Framework for ages 3 to 5, and US Kindergarten (5-6) and Grade 1 (6-7) standards: e.g. age 4 starts counting objects to 10 and comparing groups to 5; age 5 adds within 10 and starts tens and ones; age 6 adds within 20, compares numbers to 50, tells time and does 10 more/10 less.
- Writing follows typical pre-writing milestones (cross about 4 years, square about 4.5, triangle about 5): age 3 traces with full guides only; harder copying and writing from sound open at 5.
- Age 3 games are 5 questions long; ages 4+ are 8.
- Reading uses Dolch-style sight words and decodable 3 to 5 letter words; reading games never say the word before the child answers.

## The new design (release 1A)
The redesigned child experience is the app. The old journey map is no longer offered to families.
- **Home:** one Play button, a Library door and the Grown-ups button. Tapping Haathi opens the sticker book.
- **Daily adventure:** 5 stops picked by the engine: a picture-card or topic warm-up, letters or numbers, a movement stop, the other subject, then writing. One sticker at the end, not one per game.
- **Library:** four picture doors (Play, My world, Stories, Make). Shelves show 8 tiles at a time and have no Easy/Medium/Hard tabs; levels follow the engine and can be set per area in Grown-ups.
- **Help:** in choose-the-answer games the hand shows the first answer the first time a game is met, and after two misses the right answer glows.
- Families who used the old design keep all progress and see a one-time note in Grown-ups.

## Release 2 (Steps A and B of the full review)
- **Merged games:** 37 look-alike games are now 17. Letter and number merges mix their question types round by round (for example Picture and letter, Count with me, Bigger or smaller). The three writing merges that fade their help over three rounds (First strokes, Shapes, Small letters) stay whole and play a different one each time the tile is opened; an adventure keeps the one the engine chose.
- **Tile games instead of finger writing:** Build the word, Number words, One and many, and Sentence builder (word order, then the capital letter, then the full stop) replace five trace-over games.
- **New games:** Number path race and Number path to 20 (a board game against Haathi; losing never lowers stars or levels), Roll the ladoo (steer with a held finger, or by tilting the phone from age 4), Say it, hear it (a microphone button in Meet a letter and on picture cards).
- **Best stop:** the three faces are asked only in free play. An adventure ends with one question: which stop did you like best?
- **Start screen:** Haathi and one button. Share and Install moved into Grown-ups. With two or more children the start screen shows a name button for each child.
- **Grown-ups, Settings:** two new switches. "Say it, hear it" is off until a grown-up turns it on and the phone grants the microphone. The recording is played back once and discarded; it is never saved or sent. "Tilt the phone" is on by default and a finger always works.
- **Anonymous counts:** game started, game finished, adventure started and adventure finished are counted by game id only (no name, no age, no device id), through the same counter as before. Nothing is sent when the phone is offline.
- **Fixes found while testing:** every game and topic is now reachable from its shelf (the old paging could hide some once many games had been played); adding or switching a child no longer copies the previous child's progress over the new one.

## Release 3 (the "Improve" changes of the full review)
Four of the 15 were already covered by release 2 (Meet a letter say-it, Count with me, Mela shop, Small letters). The other eleven:
- **Sound baskets, Colour baskets:** the picture or shape can be dragged into a basket. Tapping the basket still works.
- **Numbers in order:** the numbers go into a line of slots, by dragging or tapping.
- **Rhyme time:** by ear. Haathi names every picture, and the written words (with the shared ending marked) appear only after the answer. Ten word families instead of three.
- **Sight words:** with the microphone switched on in Grown-ups, the child can say the word and hear it back before moving on.
- **Number line:** Haathi slides along the line (finger, or tilt plus a "Here!" button). Tapping a spot still works.
- **Equal groups:** from age 7 every second round is a times-table fact (2, 5 and 10) without pictures. The skip-count row appears after a miss.
- **Story sums:** at the picture level the child can act the story out by moving the things (drag, tap, or tap the pile). A badge counts along.
- **Magic slate:** chalk, an eight-way rangoli brush, four stamps and three shapes.
- **Label the picture, Write the missing word:** tiles first, then the word is written once. Three rounds instead of four.
- After two misses the right answer glows in these games too.

Also in this release: a game that is taller than the screen can now be scrolled instead of being cut off, and a late "tap done" prompt no longer speaks over the next game.

## Rewritten stories (release 4, live)
All 54 stories are rewritten and shown in a new story reader, for everyone. The original 54 stay in `stories/stories.js` as a fallback.
- **Emergency fallback:** open the app once with `?stories=old` at the end of the address to bring back the original stories on that phone. `?stories=new` undoes it. The choice is remembered on that phone only.
- **Stories:** all 54, each replacing its old version on the shelf. Age bands: 19 for ages 3 to 4, 17 for age 5, 18 for ages 6 to 7. Heavier epic episodes (exile, the golden deer, the war, the dice game, the house of lac) moved to 6 to 7.
- **Text sources:** `gen/stories/pilot.py` (first six, the builder and the pronunciation list) and `pilot_b1.py` to `pilot_b4.py` (the other 48). A story is published to the preview only once all its narration exists. The Gita stories reuse the original verse recordings.
- **What is new in each story:** two to four times the length, a "meet the characters" opening, two or three explained words (tap the dotted word), two pause-and-ask questions, and a "where this story comes from" page.
- **Pictures:** The Thirsty Crow is drawn as vector art (the same on every phone) and its pebbles can be tapped into the pot. Chintu's First Day uses moving emoji with things to tap. The other four use emoji with name tags and light movement.
- **Files:** `stories/pilot.js` (text and drawn art, built from `gen/stories/pilot.py` and `gen/stories/pilot_art.js`), narration in `stories/audio/` under the new story ids.

## Release 5 (Step C of the full review)
The Grown-ups page, still behind the same sum, now has three tabs.
- **Today:** a 30-second read. Minutes played, today's adventure, days in a row, the last 7 days as dots, one thing that went well, one thing to practise, and one 2-minute activity to do together away from the phone. Older tips sit under "More ideas for this week".
- **Progress:** five plain areas (Sounds and letters, Reading, Numbers, Writing, My world), each marked Getting started, Growing or Confident, with the rule written under them. The full tables (levels, every skill, letter sounds) are one tap away under "Details".
- **Settings:** everything else, unchanged, plus one new switch for Show a grown-up.
- **Show a grown-up:** after the first adventure of the day the child gets one small thing to tell or do with a parent (ten kinds, chosen by age, never the same kind twice running). The grown-up presses and holds a button for 2 seconds and the child earns a together sticker, shown in the sticker book. "Later" parks the task behind a letter button on the home screen for the rest of the day. A parent can also confirm it from the Today tab. It can be switched off in Settings.
- **Weekly summary:** on the Progress tab. Written on the phone from the last 7 days: days played, minutes, adventures finished, levels gained, sounds mastered, most played game, one activity to try. "Send on WhatsApp" opens WhatsApp with the text ready to edit. No server is involved.
- **Guess it!:** a 2-minute game for two, from age 4. The grown-up holds the phone on their forehead, the child describes the picture without saying its name. Tip the phone down for a right guess and up to pass, or the child taps the tick and the arrow. It is on the Play shelf and on the Today tab. It is not part of the daily adventure and does not move any level.
- **New things kept on the phone:** games played per day for the last 3 weeks, the dates adventures were finished, the day's task and the count of together stickers. Counts only.
- **New anonymous counts:** Grown-ups page opened (once a day), weekly summary sent, Show a grown-up shown, done and put off. The notice on the setup screen says so.
- **Voice lines:** 22 new lines in English and Hindi (`P_sg_*`, `P_guess_*`).
- **Code:** the block marked RELEASE 5 in `app.js` and the styles marked release 5 in `index.html`.

## Release 6 (Step D of the full review)
- **Tiny books:** 30 short books the child reads, written for this app and approved before building (8 samples in the review doc, then 22 more from the approved list). Starter (age 4, 1 or 2 words a page), Level 1 (age 5, one short sentence), Level 2 (ages 5 and 6, one or two sentences), Level 3 (ages 6 and 7, two or three sentences). Half are about Haathi and his forest friends, half about an Indian family at home, at the market and at school.
- **How a page works:** Haathi does not read first. The child reads, and can tap any word to hear it. Then the child taps "I read it!" (or, with the microphone on, records the page and hears it back once). After that a speaker button lets Haathi read the page with the words lighting up.
- **Where:** a "Books I can read" row at the top of the Stories shelf (from age 4), with easier books under it. For ages 5 to 7 a Tiny book takes the letters or reading stop in every other adventure; a day that meets a new letter keeps it.
- **Level:** starts from age. After 3 books at a level read with few words tapped for help, the child is offered harder books. A grown-up can set the level in Settings, or put it back to "Set by age". Level changes are listed under Progress.
- **"I read" on the stories:** ages 6 and 7, when a grown-up has switched the microphone on. A microphone button on each story page records the child reading and plays it back once.
- **Recordings:** played back once and thrown away, as before. Nothing is stored or sent.
- **Story questions:** already in the stories since release 4, so nothing new here.
- **Kept on the phone:** which Tiny books were read (date), how many words were tapped for help, and the level. Counts only. New anonymous counts: Tiny book opened and finished.
- **Files:** `books/books.js` (built from `gen/books/books.py`), narration in `books/audio/` (one file a page) and `books/audio/w/` (one file a word, played on tap). 8 new instruction lines in English and Hindi (`P_tb_*`). New picture backgrounds for the books: market, street, roof, rail, kitchen.
- **Code:** the block marked RELEASE 6 in `app.js` and the styles marked release 6 in `index.html`.

## Release 7 (Step E of the full review, part 1: six new games)
- **Shake and count** (ages 3 and 4): shake the phone like a dafli, or tap it. Each shake drops a ladoo into the jar and Haathi counts. Stop at the number asked, then press the tick. Tap a ladoo to take it out.
- **Haathi's dhaba** (ages 3 to 5): an animal customer orders, for example "2 rotis and 1 cup of chai". The child drags or taps food onto the thali and rings the bell. Vegetarian menu plus boiled egg. Ages 3 and 4 get small orders; age 5 gets bigger ones.
- **Who am I?** (ages 4 to 6): Haathi gives up to three clues ("I am long and yellow"). A wrong pick brings the next clue. 76 riddles written for the app, in the farm, wild, birds, sea, bugs, vehicles, fruits, vegetables, helpers and sky topics. Clues are files in `riddles/audio/`, fetched when needed.
- **Sound blender** (age 5): slide a finger across three letters. Each sound plays as the finger passes, then Haathi joins them into the word and the child picks the picture. Uses the grown-up's Sound Studio recording for a letter when there is one, otherwise Haathi's own sound.
- **Act-it-out sums** (age 5 to 10, ages 6 and 7 to 20): "3 birds sit on the tree. 2 more fly in." The child moves the birds (or feeds Haathi ladoos, or knocks mangoes down), then answers.
- **Slide to the number** (ages 6 and 7): tilt the phone or drag Haathi along a number line to 20, later 100, then press the tick.
- **Tilt and shake** are on by default and follow the existing Settings switch, now called "Tilt and shake the phone". A finger always works too.
- All six are in the Play shelf and can come up in adventures, at the level that suits the child.
- **Files:** `riddles/riddles.js` (built from `gen/riddles/riddles.py`), `riddles/audio/`. 51 new voice lines (`P_sk_*`, `P_dh_*`, `P_who_*`, `P_bl_*`, `P_ao_*`, `P_sl_*`), Hindi for the instruction lines. The pure letter sounds (`S_*`) are now in the sound bundle for the blender.
- **Code:** the block marked RELEASE 7 in `app.js` and the styles marked release 7 in `index.html`.

## Release 8 (Step E of the full review, part 2: the Make sandbox)
- **Make anything** sits at the top of the Make shelf for every age, with four tiles. The Magic slate tile is replaced by Draw. The slate stays as an adventure stop for the youngest.
- **Rangoli maker:** draw anywhere and the pattern repeats eight ways (both halves, both diagonals). Rangoli colours, three brush sizes, a rubber, and stamps (dot, flowers, diya, star). Undo and start again. Ages 6 and 7 get "Copy" challenges: a small rangoli to copy. Not scored.
- **Draw:** white paper, ten colours, three sizes, a rubber and twelve picture stamps. Undo and start again.
- **Story scene:** pick a place (forest, village, home, river, garden, school, market, street, roof, field, sea, mountain, day or night), then add animals, people and things. Drag to move; make bigger or smaller, turn round, or take off. When it is kept, Haathi asks the child to tell a grown-up the story.
- **My makes:** pressing the tick keeps the picture. The 12 newest of each child are kept on this phone (in the browser's own storage); the oldest drops off. Removing a child in Grown-ups removes their pictures. A child can delete a picture with two taps. **Save to phone** is for grown-ups (behind the sum), and uses the phone's share sheet where it has one, otherwise downloads the picture.
- 8 new voice lines (`P_mk_*`) in English and Hindi. New anonymous counts: a sandbox tool opened, a picture kept, a picture saved to the phone.
- **Code:** the block marked RELEASE 8 in `app.js` and the styles marked release 8 in `index.html`.

## Release 9 (feedback round: child lock, steady sound, real sounds, speed by age)
- **Child lock (game mode):** on by default. The phone's Back button does what the game's own back arrow does (on the home screen it does nothing). Long-press menus are off on child screens. Leaving or changing settings still needs the grown-up sum. A web app cannot block the Home button, so the first setup on a phone, and a card in Grown-ups, show how to lock the phone to Haathi: App pinning on Android, Guided Access on iPhone, plus Do Not Disturb. Switches in Grown-ups > Settings > Child lock, saved for the whole phone.
- **Keep the screen on** while the child plays (Wake Lock), on by default, same panel.
- **Voice no longer drops:** lines are decoded when needed and kept in a small cache (about 40 MB) instead of decoding every line at start (hundreds of MB on a phone, and new lines queued behind the backlog until they timed out). A paused or interrupted sound system is woken, and rebuilt if it stays stuck. If the phone still holds the sound back, a "Tap for sound" button appears and replays the line.
- **Speed by age:** "Haathi's speed" in Settings (set by age, normal, a bit slower, slow). By default ages 3 and 4 hear speech 14% slower with longer pauses; the voice is time-stretched in the app (WSOLA), so its pitch stays the same. Stories follow the same setting. In "Say it with me" the youngest hear the model sound three times, a little slower again.
- **Real sounds:** 16 recordings from BigSoundBank (CC0), trimmed to the best 1 to 3 seconds and set to one loudness, in `sounds.js` (played as `RS_*`): cow, dog, duck, sheep, horse, rooster, hen, goat, frog, bee, owl, mouse, sparrow, parrot, bell, drum. They replace Haathi saying "Moo!" in picture cards, Learn and "Whose voice is this?", and the drum game uses the real drum. Animals without a recording yet keep Haathi's voice. The trim of each sound is kept with the build scripts (`gen/realsnd/`, outside this repository).
- **Effects** go through their own softer channel (setting "Keep sound effects softer than Haathi's voice"), with a gentle compressor on everything.
- **Fixed:** picture-card titles standing on end (more than 6 rounds now show a small bar and "3/12", titles wrap on 2 lines at most), and cards cut off on small or sideways screens (the card now sizes to the space left).
- **Something is wrong?** panel in Grown-ups > Settings: Sound check, Reload, and a WhatsApp or copy report with the phone model, app version, last screens, sound log and error messages. No names, recordings or anything the child made.
- **Letter detective, leaf game (9.1):** the leaf covered the bottom of the card, not the letter, so small letters like a, c, e, o and s showed the same arc and could not be told apart, and the leaf could not be moved. Now the leaf covers the lower part of the letter's own shape (ages 3 and 4 see more), and each tap on the leaf slides it down a bit with a rustle. A wrong answer also peeks once. Finding the letter without peeking gets its own praise. Two new voice lines, `P_hid_peek` and `P_hid_nopeek`, in English and Hindi.
- **Game mode for the installed app (9.2):** the manifest now asks for `display: fullscreen`, so Haathi opened from the home screen fills the screen by itself, with the phone's bars hidden and no notice. The page no longer calls the browser's full-screen API: that showed Chrome's "drag from the top to exit" notice with the site address on every tap, and Back left full screen at once. In the browser Haathi is a normal page. Grown-ups > Settings > Child lock says whether game mode is on and offers Install. Phones that installed Haathi before 9.2 switch to full screen when Chrome updates the installed app, or at once after removing and installing it again.
- **Code:** the audio section of `app.js` (rewritten), the block marked RELEASE 9 in `app.js`, and the styles marked release 9 in `index.html`. Cache `haathi-v44`.
- **Back on a pinned phone (9.4):** the app added a new history step right after each Back. Chrome treats a step added without a fresh tap as trapping the user, so the next Back skipped the whole app and tried to close it; on a pinned phone it could not close and was left blank. Now a step is added only after a tap (one per tap, up to 5 in reserve), nothing is added on Back, and where Chrome has CloseWatcher (126 and later) Back goes there first. Back on the home screen does nothing and shows no message.
- **Updates arrive faster (9.3):** the offline copy now always downloads fresh files (it used to be able to store a file the browser had kept for 10 minutes), the app checks for a new version each time it comes back to the screen, and a new version takes over on the next visit to the home screen, never in the middle of a game. Grown-ups > Settings > Something is wrong? shows the version number.

Not built yet from the review: Step F.

## Release 10 (story review: approved rewrites, shelf by age, notes for grown-ups)

From the three review docs approved on 1 Dec 2026 ("review and sample rewrites", "Ramayana and Mahabharata rewrites", "Gita, polishes and starter books").

- **Rewritten:** Ramayana 1, 2, 7, 9 and 10; Mahabharata 1, 6, 9 and 10; all six Gita stories (story first, Krishna's words as one line near the end, with the Sanskrit verse). **Polished:** Ramayana 3 and 6, Mahabharata 2, 4 and 7, The Grumpy Cloud, Baby Hanuman and the Sun, Dhruva. Ramayana 8 gets a new first page (Hanuman and the ring moved there from the Shabari story).
- **Notes for grown-ups:** the "Where this story comes from" and "Did you know?" pages are no longer read aloud. Each story has a note, folded on its last screen, saying what comes from the source and what was added. "Try it" pages stay.
- **Shelf:** stories that fit the child's age come first ("For Tara, age 4"), then the rest, then the three series as one tile each. A series tile opens its episodes in order, with "Up next" on the first one not yet heard. Back from an episode returns to its series.
- **Starter books (Tiny books level 0):** the six word-list books are now tiny stories of 5 pages (a want, a repeat, a surprise). After the child reads page 3 or 4, Haathi asks one question ("What will happen to the sugarcane?").
- **Fix:** "Bharata and the Sandals" showed the text ":dash" on its first page.
- **Files:** story text in `gen/stories/pilot_b5.py` (applied on top of batches 1 to 4), narration regenerated only for clips whose words changed (voice af_heart), starter books in `gen/books/books.py`, app code in the Release 10 block of `app.js` (copy in `gen/r10_block.js`). Cache `haathi-v45`.

## Release 11 (Hindi, section by section; batch 2 and stories for ages 3 to 4)

Asked for on 1 Dec 2026: Hindi narration chosen per section, stories in Hindi too. Voice B (Kokoro `hf_beta`), chosen by Lavanya, for all Hindi. Marked "Hindi is being checked" until Lavanya has reviewed every line.

- **Grown-ups > Settings:** five switches, English or हिंदी: Stories, Haathi's instructions, Picture cards and facts, Maths and numbers, Riddles and quizzes. A family that had the old single Hindi switch on gets all five set to Hindi.
- **Stories:** the 19 stories for ages 3 to 4 are in Hindi: text on the page, narration, questions and answers, the words to tap, the last page, and the names on the pictures. Each story has an EN / हिं button in its top bar; the choice holds until the app is closed. Stories not yet translated stay English and the button says so. The shelf marks Hindi stories with a हिं badge and shows their Hindi titles when Stories is set to Hindi. A Sanskrit verse plays the same recording in both languages.
- **Picture cards:** the Hindi name, then the English name. **Maths:** numbers 0 to 100, clock times (डेढ़, ढाई, साढ़े) and story sums in Hindi words. **Quizzes and riddles:** all 107 true/false lines, the pick and sort games, and the 76 "Who am I?" riddles, with clue text on screen in Hindi.
- **Instructions:** the 348 earlier Hindi lines re-recorded in voice B (the batch 1 words, with its 14 small spelling fixes) and 61 new lines worded to fit the order the app joins them in.
- **Not in Hindi yet:** stories for ages 6 to 7 and the rest of the series (next batch; age 5 came in 11.1); captions on screen in games stay English; Hindi reading games come later (phase 2).
- **Files:** `hi/clips-hi-games.js`, `-cards.js`, `-maths.js`, `-quiz.js` (replace `clips-hi.js`), `stories/pilot-hi.js`, `stories/audio-hi/`, `riddles/audio-hi/`; sources and scripts in `tools/hindi/`; app code in the Release 11 block of `app.js` plus `langOf`/`hiKey` near the top. Cache `haathi-v46`.

### Release 11.1 (Hindi stories for age 5)

The 17 stories for age 5 are in Hindi too (Panchatantra and folk tales, Ramayana 2, 3, 7 and 8, Mahabharata 4 and 8, Gita 1, 2, 3 and 6), same voice and same rules as the ages 3 to 4 batch. Text in `tools/hindi/stories_B*.json`, narration in `stories/audio-hi/`. No app code changed: a story gets the EN / हिं button and the हिं badge as soon as its Hindi is in `stories/pilot-hi.js`. Still English: ages 6 to 7 and the rest of the series.

## Release 12 (stories with gods off the shelf while they are redrawn)

Review on 1 Dec 2026: every god in the stories was a plain emoji (Ganesha the same crowned elephant as Gajraj and close to Haathi, Rama the same prince as Akbar, Hanuman the same monkey as Chiku, Krishna an ordinary boy). Agreed: hide those 24 stories until each god has an approved drawing in its traditional form, call Hanuman and Rama's army "vanara" instead of "monkey", and replace the foreign-looking figures (wizard-hat sage, genie Yaksha, Japanese-ogre Ravana, Chinese-dragon Surasa, crowned Gajraj). The shelf says the stories are being redrawn. The list is `ST_HOLD` in the Release 12 block of `app.js`. Cache `haathi-v47`.

**Approved and live in 12.1 (1 Dec 2026): all 24 stories are back with the drawn gods; `ST_HOLD` is empty. Cache `haathi-v48`.** What was done: 26 drawings in `stories/art/gods/` (Ganesha, Krishna as a child and grown up, Rama and Lakshmana as babies and grown up, Sita, Hanuman and baby Hanuman, Anjana, Shiva, Parvati, Kartikeya, Vishnu, Brahma, Indra, Vayu, the river goddess, the Yaksha (Dharma), a rishi, Narada, Ravana, a rakshasa, Surasa, the Ocean). They are plain SVG made from a small kit (`tools/stories/kit.py`, `chars.py`) so every figure shares one style. A cast member or scene sprite written `img:<name>` draws that file instead of an emoji. `tools/stories/r12_gods.py` made the data changes: drawn cast and scene figures, gods sway instead of shaking, Gajraj without a crown (live now), and "vanara" instead of "monkey" for Hanuman and Rama's army, with vanara as a tap word (English and Hindi narration redone for those pages).

## Release 13 (General knowledge door)

Asked for on 1 Dec 2026: a separate place for general knowledge. A fifth door (💡) in the Library opens "General knowledge" with four new topics and six existing Discover topics:

- **Things Around Us** (age 3+, 23 things: school bag, scissors, broom, torch, ball, balloon...). Games: learn, find, odd one out, "What colour?", memory, sort into school bag / kitchen / toy box, true or false, quiz.
- **Sports and Games** (age 3+, 16: cricket, football, kite flying, kushti, chess, yoga, gold medal...). Sort: with a ball or without.
- **Calendar and Time** (age 4+: week, month, year, day of 24 hours, yesterday / today / tomorrow, morning to night, spring). Order games: morning to night, days of the week, months. Quiz: "How many days in a week?", "Which is the shortest month?"
- **Know India** (age 5+: lotus, Taj Mahal, Himalayas, Vande Mataram, river dolphin, 28 states and 8 union territories, many languages, Lion Capital, ISRO, Chandrayaan-3).
- Also listed: Days and Months, Festivals of India, India, India Quiz, Our World, Space (each shown from one year before its age).

The new topics stay out of My world but can turn up in the daily adventure, like any Discover topic. Pictures are emoji. Voice: English af_heart, Hindi hf_beta (cards and quiz switches). Facts were checked against the national-symbols lists (lotus, river dolphin, Vande Mataram) and the 2026 count of states; "national game" is left out because India has none officially. Content: `tools/gk/content.py` -> `tools/gk/build_gk.py` -> `gk/gk-data.js`; voice `gk/gk-clips.js`; test `tools/gk/gk_test.py`. Cache `haathi-v49`.

### Backup of the old app
The last version before the redesign is kept as the branch `classic-backup-2026-11-12` in this repository. To put it back on the main link: `git checkout origin/classic-backup-2026-11-12 -- .`, commit and push. As an emergency fallback on a single phone, opening the app with `?new=0` shows the old map again and `?new=1` returns to the new design.

## Release 14 (fixes before the Play Store)

- **One "Start over".** Settings had a "Start over for this child" button and About had a second reset with the same id, which took over the first one's tap and opened a "Delete progress" that also wiped the child's name, age and settings. The About copy is gone; "Start over" asks twice in place and keeps name, age and settings.
- **Sticker book exits.** A big ✕ at the top, the phone's Back button and a tap outside the page all close it (before, the only way out was a Back button below the screen).
- **"Books I can read" is back** on the Stories shelf for ages 4 to 7 (release 10 rebuilt the shelf and dropped the row).
- **Fonts inside the app** (fonts/): letters keep their shape offline and no request goes to Google. "Haathi Read" is a subset of Andika by SIL, renamed as its licence asks; Baloo 2 keeps Latin and Devanagari. Licences in fonts/OFL-*.txt.
- **"Getting Haathi ready…"** shows at once while the app downloads the first time, instead of a blank screen.
- **Offline audio survives updates.** Story, book and riddle audio, pictures and Hindi voices now sit in their own cache that a new release does not delete. On a release, files that did not change are no longer downloaded again: the service worker asks the server whether each file changed and keeps the old copy when it did not.

## Release 15 (clay look, set 1)

- A clay Haathi in every pose, start and home screens that follow the time of day, the adventure path, library doors and home buttons (`img/clay/`).

## Release 16 (story section)

- New shelf with a story of the day and rows; the words show one sentence at a time, in step with the voice (`stories/timing.js`, built by `tools/story-kit/timing.py`); grown-up controls sit in one menu; night colours in the evening; a pebble game in the Thirsty Crow.
- Kaku's cover picture was made with elevenlabs.io on the free plan, which does not allow commercial use. Replace it, or remake it on a paid plan, before any store release.

## Release 17 (Haathi's Word Train)

- One path from single sounds to five-letter words: 18 stations on 5 trains. One coach per letter; sh, ch, th, ng, ck, ll and ss share a double coach that says one sound. Rounds: join and pick, build, change one coach. It replaces the separate Sound blender, Build a word and Rhyme time tiles, and appears in about every second adventure.
- Words, pictures and clips: `tools/train/words.json` and `tools/train/make.py` build `train/train.js`.
- Settings, "Letter sounds in the Word Train": Haathi's first voice, my own recordings, or the ElevenLabs voice (the default; split from one take by `tools/train/add_sounds.py`). Sound Studio now lists 29 sounds.
- The sounds for j, v, w, x, y, z, q, sh, ch, th and ng are computer stand-ins. Replace them before a store release.
- The ElevenLabs letter sounds (`E_*`) come from the free plan, which does not allow commercial use: remake them on a paid plan, or use a family recording, before any store release.

## Release 18 (one clay look on every page)

- Every inner page now shares the home screen's garden, and the colour of a library door follows the child into its shelf and games (`body[data-sec]`, style block `r18`). Shelves have coloured clay tiles; letter and word cards are blue clay, numbers orange, pictures white with a coloured frame. Text on the grass always gets a white board. Titles, buttons, pop-ups, the sticker book, Make, the reading books and Grown-ups follow the same style.
