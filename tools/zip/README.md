# ZIP → county data (zip-county.json)

Used by the "Quote by ZIP" box. Built from the free US Census 2020 ZCTA–County
relationship file. County parts under 5% of a ZIP's land area are dropped.
Includes ALL counties of NC/SC/GA/TN/FL/VA, so zone changes in index.html do NOT
require a rebuild — the app decides served / zone / price at runtime.

Rebuild (only if Census data or county naming changes):
  curl -o rel.txt https://www2.census.gov/geo/docs/maps-data/data/rel2020/zcta520/tab20_zcta520_county20_natl.txt
  node extract_co.js ../../index.html        # writes co.json
  python3 -I build_zip.py rel.txt            # writes rows.json
  python3 -I build_out.py                    # writes zip-county.json → copy to repo root
