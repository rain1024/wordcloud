# Word Cloud Generator

A powerful web-based word cloud generator built with Python and Gradio. Generate beautiful, high-resolution word clouds from text with customizable settings and advanced filtering capabilities.

## Features

- **Web Interface**: Easy-to-use Gradio web interface
- **High Resolution**: Generate word clouds up to 3200x1600 pixels at 300 DPI
- **Smart Filtering**: Automatic stopword filtering with custom additions
- **Word Frequency Analysis**: Interactive table showing top 500 most frequent words
- **Real-time Search**: Filter word frequency table with live search
- **File Support**: Upload text files or use the built-in text editor
- **Export Options**: Download high-quality PNG files with timestamps
- **Auto-save Settings**: Automatically saves custom stopwords

## Installation

1. Clone the repository:
```bash
git clone git@github.com:rain1024/wordcloud.git
cd wordcloud
```

2. Initialize the project with uv:
```bash
uv init
```

3. Install dependencies:
```bash
uv add gradio matplotlib wordcloud pandas
```

## Usage

1. Start the application:
```bash
uv run app.py
```

2. Open your browser and navigate to `http://localhost:7860`

3. Use the interface to:
   - Enter text directly or upload a text file
   - Customize word cloud dimensions and appearance
   - Add words to ignore (automatically saved to `stopwords.txt`)
   - Generate and download high-resolution word clouds
   - Analyze word frequencies with the interactive table

## Configuration Files

- `content.txt`: Default text loaded when the app starts
- `stopwords.txt`: Custom words to exclude from word clouds (auto-updated)
- `pyproject.toml`: Python project configuration

## Customization

### Default Settings
- **Resolution**: 1600x800 pixels (adjustable up to 3200x1600)
- **DPI**: 300 for high-quality output
- **Max Words**: 500 (adjustable up to 1000)
- **Background**: White (customizable colors available)

### Stopwords
The application uses built-in English stopwords plus custom words from `stopwords.txt`. Any words added through the interface are automatically saved to this file.

## Dependencies

- Python 3.13+
- gradio
- wordcloud
- matplotlib
- pandas
- PIL (Pillow)

## License

This project is open source and available under the MIT License.