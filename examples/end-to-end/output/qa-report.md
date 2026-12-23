# QA report: quillon.mp4

Verdict: **PASS WITH WARNINGS**

Checks not run: none

SHA-256: `9d28f4e526ab8ba36cef1ac8032100c87748e150e5e8878cd4d03139702bb8a9`

Specification: Quillon web review copy

## Delivery conformity

| Result | Check | Detail |
|---|---|---|
| PASS | container.extension | .mp4 |
| PASS | container.faststart | moov before mdat |
| PASS | video.codec | h264 |
| PASS | video.width | 640 |
| PASS | video.height | 360 |
| PASS | video.pix_fmt | yuv420p |
| PASS | video.color_primaries | bt709 |
| PASS | video.color_transfer | bt709 |
| PASS | video.color_space | bt709 |
| PASS | video.color_range | tv |
| PASS | video.frame_rate | 25 (average 25.000) |
| PASS | video.constant_frame_rate | 0 irregular interval(s) |
| PASS | video.sample_aspect_ratio | 1:1 |
| PASS | audio.codec | aac |
| PASS | audio.sample_rate | 48000 |
| PASS | audio.channels | 2 |
| PASS | duration.target | 150 frames (6.000 s) |
| PASS | av_duration | 0.0 |

## Picture

| Result | Check | Detail |
|---|---|---|
| WARN | banding | 1 interval(s) with stepped gradients<br>00:00:02:00 (frames 50-149) banding=0.48 |
| PASS | decode | every frame decodes |
| PASS | black | no unexpected black |
| PASS | freeze | no frozen picture |
| PASS | duplicate | no repeated frames inside motion |
| PASS | dropped | no timestamp gaps or motion jumps |
| PASS | flicker | no repeating brightness reversals |
| PASS | flash | no more than three large-area flashes in any second (screening only, red flashes not assessed) |
| PASS | levels | R, G, B and Y stay inside the EBU R 103 preferred range |
| PASS | clipping | clipped areas within limits |
| PASS | fireflies | no isolated specks |
| PASS | noise | noise estimate within limit |
| PASS | interlacing | no combing |
| PASS | borders | no constant black bars |

## Audio

| Result | Check | Detail |
|---|---|---|
| PASS | audio_present | aac, 48000 Hz, 2 ch, 6.000 s |
| PASS | audio_silent | peak -1.2 dBFS |
| PASS | audio_dropout | no digital-zero gaps inside the programme |
| PASS | audio_clipping | no runs of full-scale samples |
| PASS | audio_dead_channel | every channel carries signal |
| PASS | audio_phase | stereo correlation stays above -0.5 |
