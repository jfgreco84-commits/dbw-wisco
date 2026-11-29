# DBW WISCO audit

Audit date: 29 Nov 2026. Live site only, plus the repo that publishes it. No page was changed.

This is a contractor's read. The buyer is a guy who needs a blade before the crew stands around. He has a phone, a saw, and about twenty seconds.

DBW sells diamond blades nationwide. Nothing in the recommended copy aims at Milwaukee or Wisconsin as a search market. The brand name DBW WISCO stays. Frank Greco's job title stays General Sales Manager of the Wisconsin division, because that is his title, not a local ad.

## What was checked

- Home: https://dbwwisco.com/
- All 15 rep pages in `sitemap.xml` (list at the bottom)
- 34 old nickname addresses (they answer 200, noindex, and point at the real page)
- https://dbwwisco.com/team/ (rep tools, noindex)
- robots.txt, sitemap.xml, a missing URL, http and www
- Phone width 390px on home, Frank, Adam West, Joyner Lucas, Jeff Johnson, Christian Tuska, Les, Michael Gerald, and Geoff Nurse
- Reorder and Blade Finder taps, credit-application link, rep photos, share images
- Text, call, and email buttons after the page script runs

Lab load to network idle on a fast connection was about 1.2 to 1.8 seconds. The files behind that are app.js 196 KB, catalog.js 218 KB, app.css 108 KB, plus the logo. A phone on a jobsite will feel heavier than this lab number.

## Broken right now

1. **The site is served on plain http.** `http://dbwwisco.com/` returns 200 and the full page. There is no redirect to https and no strict-transport header. `http://www.dbwwisco.com/` redirects to `http://dbwwisco.com/`, still not https. `https://www.dbwwisco.com/` does go to `https://dbwwisco.com/`. A shared http link is a trust problem and a duplicate URL.

2. **`/jeff/` opens Geoff Nurse, not Jeff Johnson.** Geoff's old nickname list includes `jeff`. Jeff Johnson's real addresses are `/jeffjohnson/`, `/jeff-johnson/`, and `/jjohnson/`. Anyone who types /jeff, or still has an old "jeff" text, lands on Geoff. The page itself works. The person is wrong.

3. **On Frank's page, at 390px, the two main buttons are below the first screen.** The rep card, the 24/7 line, and the headline push "Reorder my blades" and "Find my blade" to about 821px. The screen is 800px tall. Home is fine (buttons at about 494px). Adam, Joyner, Jeff, Les, Michael, and Geoff land between about 742 and 775px, so the buttons are on screen but tight. Frank is the page that fails.

4. **Christian Tuska's card buttons drop his name on a phone.** At 390px the card says TEXT, EMAIL, CALL. The links are correct (`sms:+12627054478`, `mailto:ctuska@diamondbladewarehouse.com`, `tel:+12627054478`). The footer still says Text Christian. The card looks unfinished.

5. **A missing address is a bare host 404.** `https://dbwwisco.com/no-such-page-xyz/` returns 404 with no DBW page and no phone number. Not a loop. Just a dead end.

Not broken, so they are not in this list: text, call, and email on the pages that were opened; `#reorder` and `#finder`; the credit application (https://www.diamondbladewarehouse.com/company-info/credit-application returns 200); every rep face photo and every `brand/share/<slug>.jpg` including `frankgreco.jpg`. Orders are not a hosted form. Send opens a text or an email. That is how the site is built, and those links are filled with the right number after the script runs.

## Top 15 fixes

Ranked by what it does for a contractor who needs a blade, then by how small the change is.

| Rank | Fix | Impact | Effort |
|---|---|---|---|
| 1 | Force https on the bare domain and on www. Send http and www to `https://dbwwisco.com/`. | High. One URL, no "not secure" bar. | Low. Host setting. |
| 2 | On a phone, put Reorder and Find above the rep card, or shorten Frank's card so those two buttons sit in the first 700px. | High. Frank's page currently hides the action. | Low. |
| 3 | Change the live H1 to a blade line. Keep the black and gold look. Proposed copy is below. | High for search and for the first read. | Low. |
| 4 | Decide what `/jeff/` should do. Do not leave it on Geoff if Jeff Johnson is the person people mean. | High. Wrong rep is a lost order. | Low, once Justin picks. |
| 5 | Give each indexed rep page one short nationwide paragraph that is actually different (name, what they sell, phone). Do not invent a city. | High. Fifteen near-copies fight each other. | Medium. |
| 6 | Keep the crawlable product paragraph in the HTML after the script runs, or give real paths (`/reorder/`, `/finder/`) instead of only `#reorder`. | High for Google. Hash pages are one page. | Medium to high. |
| 7 | Put Christian's name back on the phone buttons, or use Text / Email / Call for every rep so the card matches. | Medium. The number already works. | Low. |
| 8 | Stop calling every blade guy `jobTitle: Sales` in the schema. Use the title you already show, or leave it off. | Medium for search snippets. | Low. |
| 9 | Publish three real jobsite lines only if Justin has them in writing. The review slot is empty today. | High trust, if the words are real. Zero if they are made up. | Needs the quotes. |
| 10 | Cut the first download. catalog.js is 218 KB and app.js is 196 KB on every rep page, including a first visit that only needed a phone number. | Medium on a jobsite signal. | Medium. |
| 11 | A DBW 404 with Call Frank and Find my blade. | Low to medium. | Low. |
| 12 | Confirm Joyner Lucas's mailbox. The button correctly uses `lmillan@diamondbladewarehouse.com`. The name on the button does not match the address. If that box is live, say so in the footer in plain words or change the address. | Medium if mail bounces. Low if the box is his. | Ask, then one line. |
| 13 | Say "Les" is the name he sells under, or add the last name he uses with customers. The email is `lkubeny@`. | Low. The phone works. | Ask Justin. |
| 14 | Treat the make-it-right line and the review reward as promises you will keep, or soften them. There is no terms block and no published review. | Trust. | Low copy, if he wants it softened. |
| 15 | Leave nickname URLs as noindex, but make them real 301s to the canonical page instead of a refresh page. | Low. They already noindex. | Low. |

## Per rep page

Same structure on every page: logo, seven buttons, H1 "The right blade. Right now.", the same sub line, a rep card (except home), Text / Email / Call, then the full store. Photos loaded on the pages opened in a phone-sized browser. Schema is on every page. None of these HTML files contain the word Milwaukee. None use areaServed.

| Page | Title | Phone on the card and in the footer | Email | Photo | Phone screen | What stands out |
|---|---|---|---|---|---|---|
| https://dbwwisco.com/ | Diamond blades shipped nationwide \| DBW WISCO | (414) 213-0084 Frank | fgreco@diamondbladewarehouse.com | Logo, no rep card | Buttons at 494px. Good. | Best first screen. H1 does not say diamond blades. |
| https://dbwwisco.com/frankgreco/ | Big Frank Greco, your blade guy at DBW WISCO | (414) 213-0084 | fgreco@diamondbladewarehouse.com | frank.webp loaded | Buttons at 821px. Below the fold. | 24/7 line is why. Job title in the crawl text and schema is General Sales Manager of the Wisconsin division. |
| https://dbwwisco.com/johnanthony/ | John Anthony, your blade guy at DBW WISCO | (414) 363-0323 | janthony@diamondbladewarehouse.com | loaded | Same card pattern as Adam | Old /ronny/ and /ronny-b/ and /john-anthony/ point here, noindex. |
| https://dbwwisco.com/adamwest/ | Adam West, your blade guy at DBW WISCO | (414) 366-5237 | awest@diamondbladewarehouse.com | loaded | Buttons at 766px | /batman/ and /adam-west/ point here. No Batman on the page. |
| https://dbwwisco.com/adammisurek/ | Adam Misurek, your blade guy at DBW WISCO | (414) 520-7257 | amisurek@diamondbladewarehouse.com | loaded | Same card pattern | /miz/ points here. |
| https://dbwwisco.com/joederuki/ | Joe Deruki, your blade guy at DBW WISCO | (262) 957-9839 | jderuki@diamondbladewarehouse.com | loaded | Same card pattern | /snacks/, /joeyderuki/, and the other Joey addresses point here. Page says Joe, not Joey. |
| https://dbwwisco.com/tjsutton/ | T.J. Sutton, your blade guy at DBW WISCO | (262) 420-0326 | tsutton@diamondbladewarehouse.com | loaded | Same card pattern | /tj/ points here. |
| https://dbwwisco.com/jbbaemert/ | JB Baemert, your blade guy at DBW WISCO | (414) 916-8672 | jbaemert@diamondbladewarehouse.com | loaded | Same card pattern | /jb/ and the old spellings point here. |
| https://dbwwisco.com/robertredman/ | Robert Redman, your blade guy at DBW WISCO | (414) 573-1192 | rredman@diamondbladewarehouse.com | loaded | Same card pattern | /cutty/ and /rob-redman/ point here. |
| https://dbwwisco.com/kerrysmith/ | Kerry Smith, your blade guy at DBW WISCO | (414) 403-7004 | ksmith@diamondbladewarehouse.com | loaded | Same card pattern | /kerry/ points here. |
| https://dbwwisco.com/geoffnurse/ | Geoff Nurse, your blade guy at DBW WISCO | (414) 254-4197 | gnurse@diamondbladewarehouse.com | loaded | Buttons at 766px | /geoff/ and **/jeff/** point here. /jeff/ is the problem. |
| https://dbwwisco.com/joynerlucas/ | Joyner Lucas, your blade guy at DBW WISCO | (414) 216-1941 | lmillan@diamondbladewarehouse.com | loaded | Buttons at 766px | Email local-part does not match the name. Phone matches the card. |
| https://dbwwisco.com/michaelgerald/ | Michael Gerald, your blade guy at DBW WISCO | (803) 524-0565 | mgerald@diamondbladewarehouse.com | loaded | Buttons at 766px | South Carolina number, DBW WISCO brand. Fine if he sells nationwide under this shop. |
| https://dbwwisco.com/jeffjohnson/ | Jeff Johnson, National Sales Director, Diamond Blade Warehouse | (847) 529-7584 | jjohnson@diamondbladewarehouse.com | loaded | Buttons at 742px | United States logo. Does not say DBW WISCO. His own page is clean. /jeff/ does not come here. |
| https://dbwwisco.com/christiantuska/ | Christian Tuska, Regional Sales Manager and Equipment & Parts Specialist, Diamond Blade Warehouse | (262) 705-4478 | ctuska@diamondbladewarehouse.com | loaded | Buttons at 775px. Card labels lose his name. | Long title is why the card buttons shorten. Links are his. |
| https://dbwwisco.com/les/ | Les, your blade guy at DBW WISCO | (414) 207-2487 | lkubeny@diamondbladewarehouse.com | loaded | Buttons at 766px | First name only on the page. Email is lkubeny. |

John Anthony's phone above is the live `tel:+14143630323` written as (414) 363-0323. The others were read off the rendered card.

Schema `jobTitle` is "Sales" on every blade-guy page except Frank (his real title), Jeff (National Sales Director), and Christian (his full title). "Sales" is not what the card says.

## Wording, trust, speed, search

The voice is already close. Short lines, a real name, "text me the blade." That is the right register. What a contractor still cannot do in one glance is see diamond blades, a saw type, and a phone number in the same breath on Frank's phone screen.

Search, as it stands:

- Titles are nationwide. Home says shipped nationwide. Frank's title is the blade-guy line. Good.
- One H1 on the HTML and on the live page: "The right blade. Right now." It does not say diamond blades. The title does.
- Meta descriptions name Superblade G3, T-Rex, Dragon, and Dragon Supreme on the home page. Rep pages mostly do not.
- Sitemap has the home page and these 15 rep pages. robots.txt allows the site, blocks `/team/`, and points at the sitemap.
- No Milwaukee in titles, metas, H1s, or schema areaServed.
- Wisconsin still appears in Frank's job title, in the blade-finder line "the wrong blade in Wisconsin" (aggregate advice, not a city ad), and in the catalog line for a Milwaukee brand grinder. Those are not local landing-page targets.
- Rep pages share almost the same body. Names and phones differ. Google can fold them together.
- The store still paints most of the catalog with script. The fallback paragraph is in the HTML, then the script replaces it. The live H1 matches that fallback, which is honest. Deeper pages (`#shop`, `#finder`) are not separate addresses.

Trust:

- Testimonials list is empty. No stars, no names, no jobsites on the home page.
- The line "If my blades don't do everything I said they would, and more, I'll do whatever it takes to make it right." is on the page. It reads as Frank's word, not as a warranty with terms. Keep it only if he will say it on the phone the same way.
- A review offer ("10% off your next order") and a card promo ("Free blade when you pay this order by card") are turned on in settings. They are not made-up by this audit. They are public promises. If they are real, leave them. If they are stale, turn them off.
- No prices on the public pages. The rep confirms the number. That is the right public stance. Do not put cost, markup, or commission on the site.

Speed: the HTML is small (about 17 KB). The first real wait is the script, the stylesheet, and the catalog, together about half a megabyte before product photos and fonts. Fine on wifi. Soft on a tower signal.

## Proposed hero copy

Nationwide. No city. No em dash. Product names only where a name is needed. No price.

**Home**

- Kicker: Shipped nationwide
- H1: Diamond blades. Right now.
- Sub: Tell us the material and the saw. Concrete, asphalt, block, pipe, or rebar. We ship same day or next. Your rep calls you back with your price.
- Buttons: Reorder my blades. Find my blade.
- Under the buttons, one line: Superblade G3. T-Rex. Dragon. Dragon Supreme.

**Frank's page**

Keep the title "Big Frank Greco, your blade guy at DBW WISCO" and the heading "Big Frank, Your Blade Guy!"

Put the two buttons under that heading and above the long card on a phone.

- One line under the buttons: Diamond blades shipped nationwide. Text or call (414) 213-0084.

Do not add a Milwaukee line. Do not add a Wisconsin service-area line. The job title can stay General Sales Manager of the Wisconsin division where it already sits.

## Every rep page URL audited

Canonical pages:

1. https://dbwwisco.com/frankgreco/
2. https://dbwwisco.com/johnanthony/
3. https://dbwwisco.com/adamwest/
4. https://dbwwisco.com/adammisurek/
5. https://dbwwisco.com/joederuki/
6. https://dbwwisco.com/tjsutton/
7. https://dbwwisco.com/jbbaemert/
8. https://dbwwisco.com/robertredman/
9. https://dbwwisco.com/kerrysmith/
10. https://dbwwisco.com/geoffnurse/
11. https://dbwwisco.com/joynerlucas/
12. https://dbwwisco.com/michaelgerald/
13. https://dbwwisco.com/jeffjohnson/
14. https://dbwwisco.com/christiantuska/
15. https://dbwwisco.com/les/

Home was audited with them: https://dbwwisco.com/

Old addresses also opened (each returned 200, noindex, and a canonical to the page above):

- https://dbwwisco.com/frank/
- https://dbwwisco.com/bigfrank/
- https://dbwwisco.com/ronny/
- https://dbwwisco.com/ronny-b/
- https://dbwwisco.com/john-anthony/
- https://dbwwisco.com/batman/
- https://dbwwisco.com/adam-west/
- https://dbwwisco.com/miz/
- https://dbwwisco.com/joeyderuki/
- https://dbwwisco.com/joe-deruki/
- https://dbwwisco.com/snacks/
- https://dbwwisco.com/joey-deruki/
- https://dbwwisco.com/joey-the-stinger-deruki/
- https://dbwwisco.com/tj/
- https://dbwwisco.com/jb/
- https://dbwwisco.com/jb-bammert/
- https://dbwwisco.com/jb-baemmert/
- https://dbwwisco.com/cutty/
- https://dbwwisco.com/rob-redman/
- https://dbwwisco.com/robert-redman/
- https://dbwwisco.com/kerry/
- https://dbwwisco.com/geoff/
- https://dbwwisco.com/jeff/
- https://dbwwisco.com/joyner/
- https://dbwwisco.com/joyner-lucas/
- https://dbwwisco.com/luismillan/
- https://dbwwisco.com/luis/
- https://dbwwisco.com/luis-milan/
- https://dbwwisco.com/michael/
- https://dbwwisco.com/michael-gerald/
- https://dbwwisco.com/jeff-johnson/
- https://dbwwisco.com/jjohnson/
- https://dbwwisco.com/christian-tuska/
- https://dbwwisco.com/christian/
- https://dbwwisco.com/ctuska/

Also checked, not a rep page: https://dbwwisco.com/team/
