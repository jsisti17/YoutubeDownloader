# YouTube Video Downloader

A simple yet powerful command-line tool to download YouTube videos in various qualities and formats.

## Features

- Download videos in multiple quality options (best, 1080p, 720p, 480p, 360p)
- Support for different output formats (MP4, MKV, WebM)
- Audio-only download (MP3)
- Progress tracking with speed and ETA
- Custom output directory
- Clean and intuitive CLI interface

## Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd YoutubeDownloader
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Download

Download a video in the best available quality:
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Download with Specific Quality

Download a video in 720p:
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" -q 720p
```

Available quality options:
- `best` - Best available quality (default)
- `worst` - Lowest quality
- `1080p` - 1080p resolution
- `720p` - 720p resolution
- `480p` - 480p resolution
- `360p` - 360p resolution

### Download Audio Only

Download only the audio as MP3:
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" --audio-only
```

### Specify Output Format

Download in a specific video format:
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" -f mkv
```

Available formats:
- `mp4` (default)
- `mkv`
- `webm`

### Custom Output Directory

Specify where to save the downloaded files:
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" -o /path/to/downloads
```

### Combined Options

Download 720p video in MKV format to a custom directory:
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" -q 720p -f mkv -o ./my_videos
```

## Command-Line Arguments

| Argument | Short | Description | Default |
|----------|-------|-------------|---------|
| `url` | - | YouTube video URL (required) | - |
| `--quality` | `-q` | Video quality | `best` |
| `--format` | `-f` | Output video format | `mp4` |
| `--audio-only` | `-a` | Download audio only as MP3 | `false` |
| `--output` | `-o` | Output directory | `downloads` |

## Help

To see all available options:
```bash
python youtube_downloader.py --help
```

## Examples

1. Download best quality video:
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

2. Download 1080p video:
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" -q 1080p
```

3. Download audio only:
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" -a
```

4. Download to specific folder:
```bash
python youtube_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" -o ~/Videos
```

## Notes

- Downloaded files are saved in the `downloads` folder by default
- The tool will create the output directory if it doesn't exist
- Video title is used as the filename
- Progress is displayed with download percentage, speed, and estimated time

## Troubleshooting

### "yt-dlp is not installed" error
Make sure you've installed the dependencies:
```bash
pip install -r requirements.txt
```

### Permission errors
If you encounter permission errors when saving files, try:
- Using a different output directory with `-o`
- Running with appropriate permissions
- Checking disk space availability

## License

This project is open source and available for educational purposes.

## Disclaimer

Please respect YouTube's Terms of Service and copyright laws. Only download videos that you have the right to download.
