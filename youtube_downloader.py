#!/usr/bin/env python3
"""
YouTube Video Downloader
A simple tool to download YouTube videos with various quality options.
"""

import argparse
import sys
import os
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    print("Error: yt-dlp is not installed.")
    print("Please install it using: pip install -r requirements.txt")
    sys.exit(1)


class YouTubeDownloader:
    """YouTube video downloader using yt-dlp."""

    def __init__(self, output_dir="downloads"):
        """Initialize the downloader with output directory."""
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def download_video(self, url, quality="best", format_type="mp4", audio_only=False):
        """
        Download a YouTube video.

        Args:
            url: YouTube video URL
            quality: Video quality (best, worst, 1080p, 720p, 480p, 360p)
            format_type: Output format (mp4, mkv, webm)
            audio_only: Download audio only (mp3)
        """
        output_template = str(self.output_dir / '%(title)s.%(ext)s')

        ydl_opts = {
            'outtmpl': output_template,
            'progress_hooks': [self._progress_hook],
        }

        if audio_only:
            ydl_opts['format'] = 'bestaudio/best'
            ydl_opts['postprocessors'] = [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }]
        else:
            # Set format based on quality and type
            if quality == "best":
                ydl_opts['format'] = f'bestvideo[ext={format_type}]+bestaudio/best[ext={format_type}]/best'
            elif quality == "worst":
                ydl_opts['format'] = f'worstvideo[ext={format_type}]+worstaudio/worst[ext={format_type}]/worst'
            else:
                # Quality like 1080p, 720p, etc.
                height = quality.replace('p', '')
                ydl_opts['format'] = f'bestvideo[height<={height}][ext={format_type}]+bestaudio/best[height<={height}]/best'

            # Merge to specified format
            ydl_opts['merge_output_format'] = format_type

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                print(f"\nDownloading from: {url}")
                info = ydl.extract_info(url, download=False)
                print(f"Title: {info.get('title', 'Unknown')}")
                print(f"Duration: {info.get('duration', 0) // 60}:{info.get('duration', 0) % 60:02d}")
                print(f"Uploader: {info.get('uploader', 'Unknown')}\n")

                ydl.download([url])
                print("\n✓ Download completed successfully!")

        except yt_dlp.utils.DownloadError as e:
            print(f"✗ Download error: {e}", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            print(f"✗ Unexpected error: {e}", file=sys.stderr)
            sys.exit(1)

    def _progress_hook(self, d):
        """Hook to display download progress."""
        if d['status'] == 'downloading':
            # Display progress
            percent = d.get('_percent_str', 'N/A')
            speed = d.get('_speed_str', 'N/A')
            eta = d.get('_eta_str', 'N/A')
            print(f"\rProgress: {percent} | Speed: {speed} | ETA: {eta}", end='', flush=True)
        elif d['status'] == 'finished':
            print("\nProcessing downloaded file...")


def main():
    """Main CLI interface."""
    parser = argparse.ArgumentParser(
        description="Download YouTube videos with ease",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Download video in best quality
  python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID"

  # Download video in 720p
  python youtube_downloader.py "URL" -q 720p

  # Download audio only as MP3
  python youtube_downloader.py "URL" --audio-only

  # Specify output directory
  python youtube_downloader.py "URL" -o /path/to/downloads
        """
    )

    parser.add_argument(
        'url',
        help='YouTube video URL'
    )

    parser.add_argument(
        '-q', '--quality',
        choices=['best', 'worst', '1080p', '720p', '480p', '360p'],
        default='best',
        help='Video quality (default: best)'
    )

    parser.add_argument(
        '-f', '--format',
        choices=['mp4', 'mkv', 'webm'],
        default='mp4',
        help='Output video format (default: mp4)'
    )

    parser.add_argument(
        '-a', '--audio-only',
        action='store_true',
        help='Download audio only as MP3'
    )

    parser.add_argument(
        '-o', '--output',
        default='downloads',
        help='Output directory (default: downloads)'
    )

    args = parser.parse_args()

    print("=" * 60)
    print("YouTube Video Downloader")
    print("=" * 60)

    downloader = YouTubeDownloader(output_dir=args.output)
    downloader.download_video(
        url=args.url,
        quality=args.quality,
        format_type=args.format,
        audio_only=args.audio_only
    )


if __name__ == "__main__":
    main()
