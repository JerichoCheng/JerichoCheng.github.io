# Synthetic browser fixture

`media-pattern.mp4` is a two-second160×90 FFmpeg `testsrc2` pattern,60frames at30fps,H.264/yuv420p,noaudio,faststart. It contains no camera data, robot evidence, private media or third-party imagery. Generated offline using FFmpeg6.1.1:

```sh
ffmpeg -f lavfi -i 'testsrc2=size=160x90:rate=30:duration=2' -an -map_metadata -1 -c:v libx264 -threads 2 -crf 28 -pix_fmt yuv420p -movflags +faststart media-pattern.mp4
```

Used only in temporary test builds. Never represented as a research result or copied to production static assets.
