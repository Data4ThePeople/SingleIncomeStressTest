# Status

Project: SingleIncomeStressTest
Process: ~/.claude/d4tp-process/PROCESS.md

## Current

Post: five-takeaways-single-income
Step: complete (2g confirmed 2026-10-07)
Since: 2026-10-06

## Steps

| Step | What | Confirmed | Notes |
|---|---|---|---|
| 1  | Exploration and analysis | 2026-10-06 | Five takeaways, 7 charts (scripts/15_takeaways.py); numbers in data/processed/takeaways.json |
| 2a | Draft with brackets resolved | 2026-10-07 | Claude-drafted structure; Eric's context; Eric's essay intro added with 13 accepted edits and two AI images |
| 2b | Eric's edit, Claude's look-over | 2026-10-07 | Eric's edits to the intro reviewed; three small items reported |
| 2c | Slice markup | 2026-10-07 | Re-run: 54 slices, 11 images, 2 dividers (Eric added one after the intro), 5 FAQ entries |
| 2d | Hero 1680x1080 + alt text | 2026-10-07 | AI image (kitchen, hand holding a $5,000 repair invoice), cropped with hero fit; alt 455 characters |
| 2e | SEO | 2026-10-07 | Meta title 53, description 153, 8 keywords; Article + FAQPage (5); proposals 1-2 accepted |
| 2f | Pushed to Prismic (draft) | 2026-10-07 | Re-pushed: updated asYaRREAACkAD5Nj (uid five-takeaways-single-income), Migration Release, 54 slices |
| 2g | Mailchimp teaser | 2026-10-07 | Eric's essay intro, laid out by Claude: 5 text blocks, 4 images, hero above the button; three email JPGs under 300 KB |

## Stale

None.

## Log

- 2026-10-06 Day 2 post opened: takeaways from the Single Income Stress Test,
  promised in the viz email as "More takeaways coming tomorrow" (so for
  Wednesday, October 7, 2026). The map post's record is in
  STATUS-stress-test-viz.md. DATASETS.md carries over unchanged.
- 2026-10-06 Step 1: seven candidates explored; Eric chose five (dropped
  "costly for its pay" and housing). Order: 1 the result turns on about
  $10,000; 2 below the median there is no cushion, with San Jose as the
  example; 3 big metros that fall short are all South and West; 4 thresholds
  outran pay; 5 every large stable metro lost ground. Eric: method changes do
  not invalidate a trend, state them once; use the 1% rule for stable
  boundaries in #5; contrast #4 and #5 with the national top-down figures.
- 2026-10-06 Step 1 charts built (scripts/15_takeaways.py): 7 charts in
  posts/five-takeaways-single-income/images (slug provisional); numbers in
  data/processed/takeaways.json. Time comparisons use wage as a percent of
  threshold with no cushion, because a fixed cushion favors later years.
  Top-down figures from Census P60-289 table 2 and P60-290 tables 3 and 8.
- 2026-10-06 Step 1 confirmed by Eric. Step 2a opened: Claude drafts at Eric's
  request, words kept to explaining the charts; Eric will add context. Draft in
  posts/five-takeaways-single-income/POST.md, every number filled from
  data/processed/takeaways.json. Slug and date (October 7, 2026) are
  placeholders until Eric confirms them.
- 2026-10-06 2a: section 1 rewritten as a walkthrough (Cincinnati example; jobs
  against areas explained; chart 1 labels show share of jobs only), at Eric's
  request. Eric asked whether rent explains takeaway 5. Quick check, not in the
  post: two-bedroom rent rose faster than the median wage in 27 of the 30 large
  metros (typical 66.7% against 42.4%); with each metro's rent index held at
  2015, pay still lost ground in all 30 and about three quarters of the drop
  remained. Eric: leave the post as is; he plans a follow-up study on this.
- 2026-10-06 Eric added his context to POST.md. Look-over: numbers all match;
  one error (section 3 said the 15 metros fall short of the threshold, not the
  threshold plus $10,000) and six wording or consistency items. Eric accepted
  all seven and asked Claude to restore what he had cut from section 4 (the
  three sets of figures and how the measures differ), worked into his text.
- 2026-10-06 Steps 2a and 2b confirmed by Eric. Step 2c opened.
- 2026-10-06 2c: convert-only run. 42 slices: 1 drop cap, 19 text, 7 images, 12
  spacers, 1 embed, 1 divider, 1 blurb; 4 FAQ entries; no doubled spacers. The
  40px spacer after the embed gives way to the divider dots, as in the earlier
  takeaways posts.
- 2026-10-06 Step 2c confirmed by Eric. Step 2d: Eric chose the first chart. Hero
  = chart 1 re-rendered at hero scale (scripts/15_takeaways.py hero()), padded
  to 1680x1080; alt text 414 characters.
- 2026-10-06 Step 2d confirmed by Eric. Step 2e: meta title (53), description
  (153), 8 keywords written, aimed at the "live on one income" searches from
  the map post's assessment; schema article + FAQPage (4). Two text proposals
  sent to Eric.
- 2026-10-06 2e: Eric accepted both proposals (new question on big cities that
  have room; Frozen in 1963 link). 5 FAQ entries.
- 2026-10-06 Step back to 2d (Eric: "not loving the hero"). Four AI image
  prompts written to posts/five-takeaways-single-income/hero-prompt.md. The
  chart hero stays in place until an image is chosen.
- 2026-10-06 2d: Eric picked prompt 1 and asked for a big-ticket repair (a
  transmission replacement) and a bare-bones home. Prompt 1 revised.
- 2026-10-06 2d: first image came back as a wide shot of the whole kitchen; the
  estimate was too small to read as the surprise expense. Prompt 1 rewritten as
  a close-up across the tabletop with the estimate in the foreground.
- 2026-10-06 2d: the close-up did not work either (a sketch on blank paper, no
  sense of a bill). Eric's idea: first-person view, a hand holding up an auto
  repair invoice for $5,000 with the kitchen behind it. Prompt written.
- 2026-10-06 2d: first-person image worked for the scene; the invoice read as a
  blank sheet with three typed lines. Prompt revised to describe a real shop
  form, plus an edit-only version that swaps just the paper.
- 2026-10-06 2d: the invoice looked real but carried invented, garbled filler
  text. Prompt revised to spell out every word on the form (five line items
  that add to $5,000.00, no shop or person named) and to hold the image to
  landscape with the kitchen on the right.
- 2026-10-06 2d: Eric generated the image from the fifth prompt and dropped it in
  images/. Renamed to the hero source (jpg), cropped center to 1680x1080 with
  `hero fit`; alt text 455 characters, says it is an AI-generated
  illustration. The chart hero and its source are replaced.
- 2026-10-07 Step 2d re-confirmed by Eric; AI disclosure line added to the blurb
  at his request. Step 2e taken as confirmed with "move to 2f". Step 2f opened.
- 2026-10-07 2f: dry run then publish. Created draft asYaRREAACkAD5Nj (uid
  five-takeaways-single-income) in the Migration Release; 44 slices; 8 images
  uploaded (7 charts and the hero). Date 2026-10-07. Not verified by read-back
  (no PRISMIC_READ_TOKEN). Before publishing in Prismic: set author and tags.
- 2026-10-07 Step 2f confirmed by Eric. Step back to 2a at his request: his
  email intro goes at the start of the post. Inserted word for word with its
  brackets resolved (two AI image slots, a new two-panel chart
  00c-two-national-figures.png, and the full two-readings chart). Readability
  edits proposed as a numbered list, none applied. Image prompts in
  posts/five-takeaways-single-income/image-prompts.md.
- 2026-10-07 2a: Eric accepted all 13 readability edits to his intro; applied.
  The forest image came back without the rifle. Claude recommended a mountain
  lion in place of the man (prompts added to image-prompts.md); waiting for
  Eric's choice and image.
- 2026-10-07 2a: Eric generated the wide forest image with a mountain lion on
  the right. Original kept as images/00-forest-source.jpg; 00b-forest-wide.jpg
  is the full frame and 00a-forest-close.jpg is a 4:5 cut from its left side
  (no trace of the animal). Alt text for the wide image rewritten; the AI
  disclosure line in the blurb now covers all three AI images.
- 2026-10-07 Steps 2a and 2b re-confirmed by Eric after his own edits to the
  intro. Look-over: numbers unchanged; a trailing space, mixed curly and
  straight apostrophes, and the two-readings chart now shown twice. 2c re-run
  (54 slices) and 2f re-pushed (draft asYaRREAACkAD5Nj updated; three new
  images uploaded). 2d and 2e stand. Step 2g: EMAIL.md laid out from Eric's
  essay intro, with email exports of the two forest images and the hero.
- 2026-10-07 Eric accepted look-over items 1 and 2 (trailing space removed; the
  intro's curly apostrophes made straight to match the rest of the post) and
  left item 3 (the two-readings chart stays in both places). Draft re-pushed.
- 2026-10-07 Step 2g confirmed by Eric. five-takeaways-single-income complete
  (steps 1 through 2g confirmed). In Prismic: set author and tags, then publish
  draft asYaRREAACkAD5Nj from the Migration Release, after or with the map post
  (draft aXtuIxAAACAABefK).
- 2026-10-07 Social posts for the takeaways post, built around Eric's intro:
  an eight-slide LinkedIn carousel (scripts/16_social_carousel.py ->
  posts/five-takeaways-single-income/social/) and an X thread of five, in
  SOCIAL.md. Waiting for Eric's review.
- 2026-12-28 Redesign: five-takeaways-single-income moved to the new site design (9 pictures, titles, captions and alt text). Later edits on the live page were copied into POST.md first. Pushed to Prismic as a draft in the Migration Release; Eric publishes it. New pictures are in images/v2/.
- 2026-12-28 Redesign: stress-test-viz moved to the new site design (new cover, 1 approved text edit). POST.md now follows the live page's wording. Pushed to Prismic as a draft in the Migration Release; Eric publishes it. New pictures are in images/v2/.
