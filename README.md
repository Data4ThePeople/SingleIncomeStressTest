# The Single Income Stress Test: one paycheck against the local poverty threshold, 2015 to 2025

An interactive map that takes one person's annual pay, subtracts the local poverty threshold for their family, and subtracts money set aside for surprise expenses. It covers every U.S. metro and nonmetro area from 2015 to 2025, and the result is the excess or the shortfall.

The map is an illustration, not a poverty rate. It compares one job's pay before taxes with the threshold plus a cushion. It does not count taxes, a second earner, tax credits or aid, and it does not subtract child care, commuting or medical costs.

## Live links

- Interactive map: https://data4thepeople.github.io/SingleIncomeStressTest/
- Embed version: add `#embed=1` to the end of the map address.
- Post with the full method: https://www.data4thepeople.com/p/stress-test-viz
- Follow-up post: https://www.data4thepeople.com/p/five-takeaways-single-income

## What's here

- `dist/index.html`: the built map, one self-contained page with no outside libraries. GitHub Pages publishes this folder on every push to `main` (`.github/workflows/pages.yml`).
- `src/`: the page template and the map code (`core.js`) that `09_build_viz.py` inlines.
- `scripts/`: the numbered build pipeline, plus shared helpers (`common.py`, `albers.py`).
- `data/processed/`: the built tables: wages by area, thresholds, the crosswalk, coverage, rent-based estimates, shapes and the map data file.
- `data/ref/`: BLS area definition lists, a hand-matched crosswalk for areas the two agencies code differently, and a boundary-change table.
- `data/*pct.csv`: the data behind the first, 2024-only version of the map, used to check the rebuild against it.
- `posts/`: the two published posts and their charts and images.
- `video/`: scripts for the tutorial video and the cushion slider GIF, and their output.
- `DATASETS.md`: a full description of each source, its coverage, changes over time and known quirks.

## Data sources

| Agency | Dataset | Used for |
|---|---|---|
| U.S. Bureau of Labor Statistics | Occupational Employment and Wage Statistics (OEWS), all occupations, May 2015 to May 2025 | Annual pay at the 10th, 25th, 50th, 75th and 90th percentiles, and jobs, for each area |
| U.S. Census Bureau (thresholds from BLS) | Supplemental Poverty Measure (SPM) Thresholds by Metro Area, 2015 to 2025 | Threshold for two adults and two children, for renters, owners with a mortgage and owners without |
| U.S. Census Bureau | American Community Survey 5-year, table B25031 (median gross rent, two bedrooms) | Estimated thresholds for metros with no Census figure of their own |
| U.S. Bureau of Labor Statistics | OEWS area definitions | Counties, or New England towns, in each area by year |
| U.S. Census Bureau | Cartographic boundary files, 1:500,000 | County, town and state shapes for drawing the map |

All sources are public domain.

## How to rebuild

Requirements: Python with pandas, numpy, geopandas, shapely, pyproj, requests and matplotlib. The page build and the screenshot checks use macOS JavaScriptCore (`jsc`) and Google Chrome. A free Census API key is needed for the rent table, read as `CENSUS_API_KEY` from a private env file outside the repo. Downloads send a contact address in the User-Agent, read from `D4TP_CONTACT_EMAIL`.

`scripts/01_extract_oews.py` reads cleaned OEWS annual files from a sibling project, `../WageLorenzCurve/data/interim/`. Those files are built from the BLS May "All data" files and are not in this repo. Its output, `data/processed/oews_areas.csv`, is committed, so you can start from step 2.

Run the scripts in order from the repo root:

```
python scripts/01_extract_oews.py      # OEWS wage percentiles by area and year
python scripts/02_fetch_spm.py         # download the Census SPM threshold workbooks
python scripts/03_parse_spm.py         # parse them into one table
python scripts/04_crosswalk.py         # match each area and year to its threshold
python scripts/05_fetch_geo.py         # download Census boundary files
python scripts/06_build_geo.py         # build each area's shape in each boundary era
python scripts/07_acs_thresholds.py    # rent-based threshold estimates (needs CENSUS_API_KEY)
python scripts/08_build_data.py        # build data/processed/map_data.json
python scripts/09_build_viz.py         # build dist/index.html and check it in headless Chrome
python scripts/10_coverage.py          # which kind of threshold each area gets
python scripts/11_tieout.py            # recompute every number on the map from the source files
python scripts/12_compare_published.py # compare with the first, 2024-only version
python scripts/13_post_numbers.py      # numbers quoted in the map post
python scripts/15_takeaways.py         # numbers and charts for the takeaways post
```

`14_hero.py`, `16_social_carousel.py` and the scripts in `video/` make images and video for the posts and are not needed for the map.

## Method notes

- Each area and year gets a threshold in this order: a metro the Census Bureau names, a metro matched by hand where the codes differ, the state's figure for its smaller metros (or our estimate), and for rural areas the state's nonmetro figure. Nothing is guessed for an area with no published figure.
- For metros with no Census figure of their own, the threshold is estimated with the Census formula, national threshold x (housing share x rent index + 1 - housing share), using ACS two-bedroom rents. These areas are hatched on the map, and a switch on the page returns to Census figures only.
- Other family sizes use the Census Bureau's own equivalence scale applied to the two-adult, two-child threshold.
- Each year is drawn on that year's BLS area boundaries. The change view compares an area only when its outline and its kind of threshold are the same in both years.
- Dollars are not adjusted for inflation. Each year uses that year's pay and that year's threshold.

Data 4 The People
