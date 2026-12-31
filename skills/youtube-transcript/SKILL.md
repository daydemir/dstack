---
name: youtube-transcript
description: "Use whenever the user shares a youtube.com or youtu.be URL, instead of fetching the page: Astra watches and listens to the video, and yt-dlp lists channels and playlists."
---

Fetching a YouTube page returns little and is often throttled. Download the video and have Astra watch it. This needs `yt-dlp` and `ffmpeg` on PATH.

1. **List a channel or playlist.** Describe it from its titles, then watch only the videos the request needs.

   ```sh
   yt-dlp --flat-playlist -I :30 --print '%(duration_string)s  %(title)s  %(url)s' URL
   ```

2. **Download.** Run `darma storage check`, then download each video into its own new folder in your scratchpad:

   ```sh
   yt-dlp --no-playlist --no-simulate -o 'DIR/video.%(ext)s' \
     -f 'bv*[ext=mp4][height<=720][filesize_approx<280M]+ba[ext=m4a][filesize_approx<230M]' \
     --print title --print channel --print '%(upload_date>%Y-%m-%d)s' --print duration_string \
     --print description --print after_move:filepath URL
   ```

   It prints the title, channel, upload date, length, description and file path. The size filters pick the sharpest picture up to 720p that fits Astra's upload limit.

   An old `yt-dlp` is the usual cause of a download error. Note `python3 --version`, then run `HOMEBREW_NO_AUTO_UPDATE=1 HOMEBREW_NO_INSTALL_CLEANUP=1 HOMEBREW_NO_INSTALLED_DEPENDENTS_CHECK=1 brew upgrade yt-dlp` and retry. The upgrade can install a newer Python that takes over the `python3` launchd jobs run. If the version moved, restore it: `brew unlink python@NEW && brew unlink python@OLD && brew link python@OLD`.

3. **Watch.** Follow "Video" in the `choosing-models` skill. Add the title, channel and description to the brief: Astra needs them to spell names it only hears.

4. **Report.** Name the video by its title and channel, and give the timestamps behind each claim. Check product, person and company names against the description. Then delete the folder.
