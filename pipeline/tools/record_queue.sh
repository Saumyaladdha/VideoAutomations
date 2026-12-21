#!/bin/sh
# Records the videos of several lessons, N at a time, then checks each one.
# usage: sh pipeline/tools/record_queue.sh <log folder> <N at a time> <lesson id> [<lesson id> …]      (run from the project root)
# For each lesson: build.py, record.js, videocheck.py. One log per lesson in the log folder; a line per finished lesson in queue.log.
if [ "$1" = "--one" ]; then
  LOG="$2"; id="$3"; log="$LOG/$(basename "$id").log"
  { python3 pipeline/steps/step07_build/build.py "$id" && node pipeline/steps/step10_video/record.js "$id" && python3 pipeline/steps/step10_video/videocheck.py "$id"; } > "$log" 2>&1
  echo "$id exit=$? $(grep -E "Result" "$log" | tail -1) $(date +%H:%M)" >> "$LOG/queue.log"; exit 0
fi
LOG="$1"; N="$2"; shift 2; mkdir -p "$LOG"
printf '%s\n' "$@" | xargs -P "$N" -n 1 sh "$0" --one "$LOG"
echo "QUEUE-DONE $(date +%H:%M)" >> "$LOG/queue.log"
