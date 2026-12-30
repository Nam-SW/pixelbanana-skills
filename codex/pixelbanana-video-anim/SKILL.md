---
name: pixelbanana-video-anim
description: Make eight-direction idle and walking sprite sheets from Gemini Veo video in desktop Chrome, or extract pixel frames from an existing video made for this workflow. Use for video-based pixel animation requests.
---

# Video to directional sprites

Read the Browser protocol in the installed sibling pixelbanana-anim/SKILL.md first. Use its upload, authentication, quota, local input and retry rules. Use the actual installed absolute lab paths V (this skill), PB (pixelbanana). Use absolute filenames and a fresh [a-z0-9_]+ job ID. Substitute placeholders and quote inputs safely. Commands use PowerShell or bash variables. Preserve the job ID when resuming.

On Windows PowerShell, set `$env:PYTHONUTF8 = "1"` in the same session as the tools. Process one video job at a time because the upload directory is shared.

## Before generation

Check Python 3.11+, numpy, Pillow, scipy, and FFmpeg via PATH or imageio_ffmpeg. Ask before installing dependencies. Confirm the intended Gemini account supports video creation and preferably 2048 px images. A 1024 px grid is more prone to drift. If only image generation is available, offer pixelbanana-anim. Do not silently switch to paid Flow or another provider. Never send private references outside the authorized request. For a supplied MP4 with an existing job, skip straight to extraction.

## Build the sheet and start frame

1. Prefer a supplied transparent 1x PNG up to 256 px: `python "$V/tools/vanim.py" ref <job> --pixel "<png>" --subject "<subject>"`. Otherwise use `python "$PB/tools/gemini_pixel.py" prep <job> 32 "<subject>" --kind front --out-px 2048`, draw the image with the browser protocol and run `python "$V/tools/vanim.py" ref <job> --height 32 --subject "<subject>" --image "<download>"`. Match both sizes when changing 32. Inspect the reference.
2. Run `python "$V/tools/vanim.py" grid <job> --subject "<subject>" --out-px 2048`. Use the observed image resolution. Upload the printed 3×3 canvas and paste the generated grid prompt as text. Run `python "$V/tools/vanim.py" read <job> --image "<grid-download>"`. If rejected, inspect the diagnostic and recover the input with `python "$V/tools/vanim.py" show <job> grid`. Never feed a rejected grid to video generation.
3. Inspect the generated 4×2 start image for eight distinct directions. Check the planned 4 s idle and 4 s walk. Retrieve paths with `python "$V/tools/vanim.py" show <job> video`. In a fresh Gemini chat select Upload & tools → Create video (업로드 및 도구 → 동영상 만들기). Confirm video mode before attaching the start image. Paste the complete video prompt. Send once, wait for completion, then download the MP4. Do not repeat video generation without approval. If interrupted, retain the job and start image for resumption.

## Extract locally

Run `python "$V/tools/vanim.py" pixel <job> --video "<mp4>" --fps 12`. Use the matching job's saved start frame and timing. Inspect framing match, grid warnings, and Test/out/vanim/<job>/idle and walk check images for drifting faces, direction changes, clipped feet or moving backgrounds. Report defects. Re-extracting a saved video costs no generation credits. Return the combined idle_walk GIF, both sheets and their sheet.json metadata, direction GIFs, actual frame rate and dimensions. Never claim all directions passed without inspecting the results.
