# Groove Catalog

Single flat lookup table across every `research/grooves/` subfolder. `skills/build-midi/SKILL.md`
checks this file (Name/Aliases columns) before composing whenever an idea names or implies
an artist, band, or specific style. See `README.md` in this directory for the citation
standard, and "Keeping CATALOG.md in sync" below for the maintenance rule.

**Status** column: `full` = built via a real multi-agent research batch (see README.md's
citation standard); `lightweight` = built via `build-midi`'s auto-research fallback (1-2
searches, not a full batch) — treat its claims as more provisional than a `full` doc's;
`user-validated` = not from written research at all, confirmed by ear against a real
practitioner's specific use case in a build session — solid for that narrow purpose, not
a genre-wide claim (see the doc's own "Status" section for detail).

| Name | Aliases | Genre folder | Doc path | Descriptor | Status |
|---|---|---|---|---|---|
| Texas Shuffle (SRV) | Stevie Ray Vaughan \| Double Trouble \| Chris Layton \| Tommy Shannon \| Pride and Joy | grooves/ | `texas_shuffle.md` | Four-on-the-floor kick, triplet hi-hat/ghost-snare, walking-quarter bass | full |
| Chicago Blues | Muddy Waters \| Little Walter \| electrified blues \| Chicago shuffle | grooves/ | `chicago_blues.md` | Urban, amplified, ensemble-driven blues; tighter rhythm section than Delta | full |
| Delta Blues | Robert Johnson \| Son House \| Mississippi Delta \| slide guitar blues | grooves/ | `delta_blues.md` | Solo/small-format rural blues, rubato phrasing, slide guitar hallmark | full |
| Lightnin' Hopkins | Texas country blues \| conversational blues | grooves/ | `lightnin_hopkins.md` | Older, looser, conversational Texas blues; distinct from the SRV shuffle | full |
| Albert Collins | Master of the Telecaster \| Ice Man | grooves/ | `albert_collins.md` | Icy staccato attack, space, stop-time punctuation | full |
| John Lee Hooker | one-chord boogie \| foot-stomp blues | grooves/ | `john_lee_hooker.md` | One-chord drone/boogie built on a foot-stomp pulse | full |
| Freddie King | Texas Cannonball | grooves/ | `freddie_king.md` | Bridges Texas/Chicago blues; tighter Federal-era shuffle vs. funkier Shelter-era | full |
| Honky-Tonk | barroom country \| two-step | country/ | `country/honky_tonk.md` | Foundational small-combo "loud room" country feel, no horns | full |
| Golden Age / Classic Country | 1950s-70s country | country/ | `country/golden_age_classic_country.md` | Vocal-first, sparse arrangement philosophy (not a fixed pattern) | full |
| Ray Price Shuffle (Country) | Texas two-step \| country 4/4 shuffle | country/ | `country/ray_price_shuffle.md` | Country's 4/4 walking-bass shuffle; country-side of the same Ray Price origin as `texas_shuffle.md` | full |
| Nashville Sound | Owen Bradley \| Chet Atkins \| Patsy Cline \| Jim Reeves | country/ | `country/nashville_sound.md` | Studio-polished, controlled country production style | full |
| Bakersfield Sound | Buck Owens \| Merle Haggard | country/ | `country/bakersfield.md` | Bright, electric, driving reaction against the Nashville Sound | full |
| Outlaw Country | Waylon Jennings \| Willie Nelson | country/ | `country/outlaw.md` | Less-produced, artist-controlled country; Waylon (tight/chugging) vs. Willie (elastic/behind-beat) | full |
| Western Swing | Bob Wills \| Texas Playboys | country/ | `country/western_swing.md` | Jazz-informed country dance-band music, most jazz DNA of the collection | full |
| Bluegrass | Bill Monroe \| string band | country/ | `country/bluegrass.md` | Acoustic hard-driving string-band precision; mandolin=snare, bass=kick roles | full |
| Rockabilly | Johnny Cash \| Tennessee Two \| Sun Records | country/ | `country/rockabilly.md` | Sun Records-era country plus early rock and roll, "boom-chicka-boom" | full |
| Train Beat / Boom-Chicka (Drummed) | country gospel \| funky farm night \| boom-chicka pocket \| driving up-tempo country | country/ | `country/train_beat_boom_chicka.md` | Full-kit train beat: kick every beat, snare accents the "&" (never the downbeat) with a softer "e" pickup on beats 1 & 3 | user-validated |
| Cajun / Tex-Mex | conjunto \| norteño \| Flaco Jiménez \| polka country | country/ | `country/cajun_tex_mex.md` | Accordion-driven conjunto/norteño dance music, German/Mexican polka lineage | full |
| Country Waltz | 3/4 country ballad \| Tennessee Waltz | country/ | `country/country_waltz.md` | 3/4-time country ballads | full |
| 90s Neotraditional Country | George Strait \| Reba McEntire \| Dwight Yoakam \| New Traditionalists | country/ | `country/neotraditional_90s.md` | 1984-1996 "New Traditionalist" movement, reaction to pop-crossover country | full |
| Modern Worship — Instrument Roles | worship band \| praise band | modern_worship/ | `modern_worship/instrument_roles.md` | Not an artist/style doc — per-instrument arrangement guidance for modern worship | full |
| Modern Worship — Templates | worship arrangement \| praise song structure | modern_worship/ | `modern_worship/templates.md` | Not an artist/style doc — 5 song-type arrangement templates | full |
| British Invasion | Beatles \| Rolling Stones \| Ringo Starr \| Charlie Watts \| early 60s rock | rock/ | `rock/british_invasion.md` | Early Beatles/Stones (~1963-66); distinctive non-generic drummers, straight subdivision | full |
| Classic / Arena Rock | Led Zeppelin \| John Bonham \| Queen \| Brian May \| Boston \| Tom Scholz | rock/ | `rock/classic_arena_rock.md` | Powerful tom-heavy drumming, heavily layered/orchestrated guitar production | full |
| Punk | Ramones \| Tommy Ramone \| Sex Pistols | rock/ | `rock/punk.md` | Fast, narrow, deliberately consistent pocket — a contrast case, not "zero humanization" | full |
| 90s Alt / Grunge | Nirvana \| Kurt Cobain \| Soundgarden \| Matt Cameron \| Pearl Jam | rock/ | `rock/90s_alt_grunge.md` | Loud-quiet-loud dynamics; Soundgarden's real odd time signatures (5/4, 7/8, 7/4, 15/8) | full |
| James Brown | Clyde Stubblefield \| Jabo Starks \| Funky Drummer \| on the one | funk_soul/ | `funk_soul/james_brown.md` | Straight 16th grid, syncopated snare/ghost notes, downbeat-emphasized "on the one" feel | full |
| Sly and the Family Stone | Larry Graham \| slap bass \| Greg Errico \| Family Affair | funk_soul/ | `funk_soul/sly_and_the_family_stone.md` | Electric slap-bass origin (nuanced, not absolute "invention"); drum-machine/live-drum blending | full |
| Parliament-Funkadelic | George Clinton \| Bootsy Collins \| P-Funk \| the One | funk_soul/ | `funk_soul/parliament_funkadelic.md` | Looser, effects-laden bass; "the One" extended into a whole-band philosophy; jam-oriented arrangements | full |
| Motown | James Jamerson \| Benny Benjamin \| Funk Brothers \| Motown Sound | funk_soul/ | `funk_soul/motown.md` | Melodic, chromatic, syncopated lead bass; documented four-beat drum pattern | full |
| Stax / Southern Soul | Al Jackson Jr. \| Booker T and the MGs \| Duck Dunn \| Memphis soul \| Green Onions | funk_soul/ | `funk_soul/stax_southern_soul.md` | Extremely tight, restrained "less is more" drumming; economical hook-based bass | full |

## Keeping this file in sync

See "CATALOG.md: the flat lookup table" in `README.md` for the maintenance rule — new rows
get added here in the same commit as the doc they describe, every time.
