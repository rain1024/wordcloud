from wordcloud import WordCloud
import matplotlib.pyplot as plt


def main():
    with open("content.txt", "r", encoding="utf-8") as file:
        text = file.read()

    wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)

    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation="bilinear")
    plt.axis("off")
    plt.title("Word Cloud from content.txt")
    plt.tight_layout(pad=0)
    plt.savefig("wordcloud.png", dpi=300, bbox_inches="tight")
    plt.show()

    print("Word cloud generated successfully!")
    print("Saved as 'wordcloud.png'")


if __name__ == "__main__":
    main()
