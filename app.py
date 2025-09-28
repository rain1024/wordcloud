import gradio as gr
from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt
from io import BytesIO
from PIL import Image
import datetime
from collections import Counter
import pandas as pd


def generate_wordcloud(text, width=1600, height=800, background_color="white", max_words=500, ignore_words=""):
    if not text:
        return None, None, None

    # Save stopwords to file
    if ignore_words:
        with open("stopwords.txt", "w", encoding="utf-8") as f:
            f.write(ignore_words)

    # Start with default STOPWORDS
    stopwords = set(STOPWORDS)

    # Add custom stopwords from user input
    if ignore_words:
        custom_stopwords = set(word.strip().lower() for word in ignore_words.split(",") if word.strip())
        stopwords.update(custom_stopwords)

    wordcloud = WordCloud(
        width=width,
        height=height,
        background_color=background_color,
        max_words=max_words,
        stopwords=stopwords
    ).generate(text)

    fig, ax = plt.subplots(figsize=(20, 10))  # Larger figure
    ax.imshow(wordcloud, interpolation="bilinear")
    ax.axis("off")
    plt.tight_layout(pad=0)

    buf = BytesIO()
    plt.savefig(buf, format="png", dpi=300, bbox_inches="tight")  # Higher DPI
    plt.close()

    buf.seek(0)
    img = Image.open(buf)

    # Create a downloadable file
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"wordcloud_{timestamp}.png"
    img.save(filename, dpi=(300, 300))  # Save with high resolution

    # Get word frequencies
    word_frequencies = wordcloud.words_
    # Create a DataFrame for the frequency table
    freq_df = pd.DataFrame(
        [(word, freq) for word, freq in word_frequencies.items()],
        columns=["Word", "Frequency"]
    )
    freq_df = freq_df.sort_values("Frequency", ascending=False).head(500)  # Show top 500 words
    freq_df["Frequency"] = freq_df["Frequency"].round(4)

    return img, filename, freq_df


def load_from_file(file):
    if file is None:
        return ""
    content = file.read()
    if isinstance(content, bytes):
        content = content.decode("utf-8")
    return content


def load_default_content():
    try:
        with open("content.txt", "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return ""


def load_stopwords_from_file():
    try:
        with open("stopwords.txt", "r", encoding="utf-8") as f:
            content = f.read().strip()
            return content
    except FileNotFoundError:
        return ""


with gr.Blocks(title="Word Cloud Generator") as app:
    gr.Markdown("# Word Cloud Generator")
    gr.Markdown("Generate beautiful word clouds from your text!")

    # Load default content and stopwords
    default_content = load_default_content()
    default_stopwords = load_stopwords_from_file()

    with gr.Tabs():
        with gr.Tab("Text Input"):
            text_input = gr.Textbox(
                label="Enter your text",
                placeholder="Paste or type your text here...",
                lines=10,
                value=default_content
            )

        with gr.Tab("File Upload"):
            file_input = gr.File(label="Upload a text file", file_types=[".txt"])
            file_content = gr.Textbox(
                label="File content (editable)",
                lines=10,
                interactive=True
            )
            file_input.change(load_from_file, inputs=[file_input], outputs=[file_content])

    with gr.Row():
        with gr.Column():
            gr.Markdown("### Settings")
            width_slider = gr.Slider(
                minimum=800, maximum=3200, value=1600, step=100,
                label="Width"
            )
            height_slider = gr.Slider(
                minimum=400, maximum=1600, value=800, step=50,
                label="Height"
            )
            bg_color = gr.Dropdown(
                choices=["white", "black", "lightgray", "darkgray", "lightblue"],
                value="white",
                label="Background Color"
            )
            max_words_slider = gr.Slider(
                minimum=50, maximum=1000, value=500, step=50,
                label="Maximum Words"
            )
            ignore_words_input = gr.Textbox(
                label="Words to Ignore (comma-separated)",
                placeholder="e.g., the, and, is, to, of",
                value=default_stopwords
            )

        with gr.Column():
            output_image = gr.Image(label="Generated Word Cloud", type="pil")
            download_file = gr.File(label="Download Word Cloud", visible=False)

    generate_btn = gr.Button("Generate Word Cloud", variant="primary")

    # Add word frequency table with filter below
    with gr.Row():
        with gr.Column():
            filter_input = gr.Textbox(
                label="Filter words (type to search)",
                placeholder="Type to filter the frequency table...",
                value=""
            )
            freq_table = gr.Dataframe(
                label="Word Frequency Table (Top 500 Words)",
                headers=["Word", "Frequency"],
                datatype=["str", "number"],
                col_count=(2, "fixed"),
                interactive=False
            )

    # Store the full dataframe
    full_freq_df = gr.State(None)

    def process_text(text_input, file_content, width, height, bg_color, max_words, ignore_words):
        text = text_input if text_input else file_content
        img, filename, freq_df = generate_wordcloud(text, width, height, bg_color, max_words, ignore_words)
        if img:
            return img, gr.File(value=filename, visible=True), freq_df, freq_df
        return None, gr.File(visible=False), None, None

    def filter_table(filter_text, full_df):
        if full_df is None:
            return None
        if not filter_text:
            return full_df

        # Filter the dataframe based on the search text
        filtered_df = full_df[full_df["Word"].str.contains(filter_text, case=False, na=False)]
        return filtered_df

    generate_btn.click(
        process_text,
        inputs=[text_input, file_content, width_slider, height_slider, bg_color, max_words_slider, ignore_words_input],
        outputs=[output_image, download_file, freq_table, full_freq_df]
    )

    filter_input.change(
        filter_table,
        inputs=[filter_input, full_freq_df],
        outputs=freq_table
    )


if __name__ == "__main__":
    app.launch()