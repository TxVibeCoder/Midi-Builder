# Country Groove Research

Country-music groove/feel references, organized the same way as `research/grooves/`
generally (see the top-level `research/grooves/README.md` for the full citation standard
and the "humanize by role" methodology — this doc doesn't repeat that, just adds
country-specific findings).

## Primary source: PBS's Ken Burns "Country Music" branches pages

Nearly every claim checked in this batch traced back to a real, citable source: PBS's
Ken Burns *Country Music* documentary companion site has a dedicated "Branches of Country
Music" hub (`pbs.org/kenburns/country-music/branches-of-country-music`) with sub-pages for
Western Swing, Honky-Tonk, Bakersfield Sound, Bluegrass, Texas Shuffle, Rockabilly, and the
1984-1996 "New Traditionalist" era, plus the Country Music Hall of Fame's own artist bio
pages (Bob Wills, Owen Bradley, Waylon Jennings, Flaco Jiménez) and the Texas State
Historical Association's handbook (Texas-Mexican conjunto). This is a genuinely strong
citation base — better than the blues research batch, where sources were more scattered.

## The swing-ratio table: verify before you believe it

The largest batch of specific numbers in the original research (a full genre-by-genre swing
percentage table — "Ray Price shuffle 62-67%, honky-tonk 60-66%, western swing 58-64%,
Bakersfield 54-60%, rockabilly 52-58%," etc.) was checked against real sources and **none of
it held up**. The tell: these percentages map almost exactly onto the MPC3000's fixed
hardware swing steps (50/54/58/62/66/71%) — already flagged as unverified DAW folklore in
`research/grooves/README.md` — just redistributed across a country-genre list in roughly
"how shuffle-y does this genre sound" order, not from any measured analysis per genre.
**Treat every percentage in the country docs below as an unsourced heuristic unless a doc
explicitly says otherwise** (the arithmetic facts — 50%=straight, 66.7%=true triplet swing —
are still real, per the top-level README; genre-specific numbers are not).

## What's real vs. what needed correcting

Verification caught several real corrections worth flagging up front (see individual docs
for detail):
- "Classic country" is a radio-format marketing label, not a scholarly genre period —
  historians use "Golden Age of country music" instead.
- The original "New Traditionalists" PBS quote names **Reba McEntire, George Strait, and
  Dwight Yoakam** specifically — not Randy Travis and the Judds (era-associated, but not
  that named trio).
- The Tennessee Two (Johnny Cash's early backing band) originally had **no drummer at all**
  — drums were added later, becoming the Tennessee Three. Don't assert a snare-on-2-and-4
  pattern for the earliest Sun Records recordings.
- Cajun two-step is **not** reliably straight/unswung — Western swing crossover means it's
  often played with real swing feel, varying by song and era.
- Ray Price and George Jones are not specifically documented as country-*waltz* artists
  (Price is shuffle-famous); don't pair them with the waltz subgenre without a real source.

## Docs in this directory

- `honky_tonk.md` — barroom two-step/shuffle, the foundational "loud room" country feel
- `golden_age_classic_country.md` — vocal-first, sparse arrangement (not honky-tonk's dance floor)
- `ray_price_shuffle.md` — country's 4/4 walking-bass shuffle (cross-references the blues `texas_shuffle.md`)
- `nashville_sound.md` — Owen Bradley/Chet Atkins studio-polished production style
- `bakersfield.md` — Buck Owens/Merle Haggard's electric reaction against Nashville Sound
- `outlaw.md` — Waylon Jennings/Willie Nelson, less-produced, artist-controlled
- `western_swing.md` — Bob Wills, jazz-informed dance-band country
- `bluegrass.md` — Bill Monroe, acoustic hard-driving string-band music
- `rockabilly.md` — Sun Records-era, Johnny Cash's "boom-chicka-boom"
- `train_beat_boom_chicka.md` — full-kit drummed train beat for country gospel/driving
  up-tempo styles; user-validated by ear, not documentary-researched (see its own Status
  section) — distinct from `rockabilly.md`'s drummerless original
- `cajun_tex_mex.md` — conjunto/norteño, accordion-driven dance music
- `country_waltz.md` — 3/4 time country ballads
- `neotraditional_90s.md` — 1984-1996 "New Traditionalist" movement
