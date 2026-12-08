#!/bin/bash
# Download cover images and Library of Congress records for every work that
# has an ISBN or an LCCN in its frontmatter. Skips anything already downloaded.
#
#   bash scripts/get-covers.sh
#
# Covers come from Open Library, falling back to Google Books. A cover that
# turns out wrong (blank, a text page) goes in sources/covers-rejected/ so it
# is not fetched again.
# Other images (show logos, video keyframes) go to sources/images/<id>.jpg:
# from a work's image_url, or for a YouTube url, the video's own thumbnail.
# LC records (MODS XML) come from lccn.loc.gov, which sometimes answers
# "busy": just run the script again later and it fetches only what's missing.
# Afterwards, run: python3 scripts/update-lc-subjects.py

cd "$(dirname "$0")/.." || exit 1
mkdir -p sources/covers sources/lc-records sources/images

isbns=$(grep -h '^isbn:' works/*.md | sed -E 's/^isbn: *"?([0-9Xx]+)"?.*/\1/' | sort -u)
lccns=$(grep -h '^lccn:' works/*.md | sed -E 's/^lccn: *"?([0-9a-z]+)"?.*/\1/' | sort -u)

for i in $isbns; do
  [ -s "sources/covers/$i.jpg" ] && continue
  [ -e "sources/covers-rejected/$i.jpg" ] && continue  # checked by eye and refused
  curl -sfL -m 20 -o "sources/covers/$i.jpg" "https://covers.openlibrary.org/b/isbn/$i-M.jpg?default=false" \
  || curl -sfL -m 20 -o "sources/covers/$i.jpg" "https://books.google.com/books/content?vid=ISBN$i&printsec=frontcover&img=1&zoom=1" \
  || { rm -f "sources/covers/$i.jpg"; echo "No cover: $i"; }
  sleep 1
done

for f in works/*.md; do
  id=$(basename "$f" .md)
  [ -s "sources/images/$id.jpg" ] && continue
  src=$(grep -m1 '^image_url:' "$f" | sed -E 's/^image_url: *"?([^"]*)"?.*/\1/')
  if [ -z "$src" ]; then
    yt=$(grep -m1 '^url:' "$f" | sed -nE 's/.*(youtube\.com\/watch\?v=|youtu\.be\/)([A-Za-z0-9_-]{11}).*/\2/p')
    [ -n "$yt" ] && src="https://img.youtube.com/vi/$yt/hqdefault.jpg"
  fi
  [ -z "$src" ] && continue
  curl -sfL -m 20 -o "sources/images/$id.jpg" "$src" || { rm -f "sources/images/$id.jpg"; echo "No image: $id"; }
  sleep 1
done

for n in $lccns; do
  grep -q "<mods" "sources/lc-records/$n.xml" 2>/dev/null && continue
  curl -sfL -m 20 -o "sources/lc-records/$n.xml" "https://lccn.loc.gov/$n/mods" || echo "No LC record: $n"
  grep -q "<mods" "sources/lc-records/$n.xml" 2>/dev/null || echo "LC busy, try again later: $n"
  sleep 3
done

echo "Covers: $(ls sources/covers | wc -l | tr -d ' '). Images: $(ls sources/images | wc -l | tr -d ' '). LC records: $(grep -l '<mods' sources/lc-records/*.xml 2>/dev/null | wc -l | tr -d ' ')."
