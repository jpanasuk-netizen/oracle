# ffmpeg: run with cwd + relative .ass path, never absolute Windows paths

Trigger: burning subtitles via ffmpeg `ass=`/`subtitles=` filter on Windows.
Action: run ffmpeg with cwd=OUT_DIR and pass the relative `.ass` filename inside the filter.
Why: absolute Windows paths contain colons, which ffmpeg's filter parser treats as filter-arg separators → `'original_size' parse error` / unreadable path. Relative path with cwd sidesteps the whole escaping problem.
Rule: never embed a drive letter in an ffmpeg filter argument; cd into the working dir instead.
