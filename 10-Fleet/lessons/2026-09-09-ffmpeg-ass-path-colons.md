# Windows path colons break ffmpeg ass filter
TRIGGER: ffmpeg command with an absolute Windows path inside `ass=`/`subtitles=` filter → parse error mentioning 'original_size' or unterminated filter.
ACTION: Run ffmpeg with cwd=OUT_DIR and pass a RELATIVE .ass filename in the filter (no drive colon — colons are filter-arg separators).
WHY: The `:` in `C:\...` is parsed as a filter option delimiter, not a path separator.
RULE: Never embed absolute Windows paths in ffmpeg filter strings; chdir first, use bare filenames.
