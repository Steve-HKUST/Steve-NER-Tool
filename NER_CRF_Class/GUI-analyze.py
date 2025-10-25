import sys
import os
import matplotlib
import matplotlib.pyplot
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QPlainTextEdit, QLineEdit, QPushButton, QLabel, QMessageBox
)
from collections import Counter
from matplotlib.font_manager import FontProperties

def plot_frequency():
    raw_text = text_input.toPlainText()
    target_tag = tag_input.text().strip()

    if not raw_text or not target_tag:
        QMessageBox.warning(window, "Input Error", "Please provide both text and tag.")
        return

    words = raw_text.strip().split()
    tag_counter = Counter()

    for item in words:
        if '/' not in item:
            continue
        try:
            word, tag = item.rsplit('/', 1)
            if tag == target_tag:
                tag_counter[word] += 1
        except ValueError:
            continue

    if not tag_counter:
        QMessageBox.information(window, "No Data", f"No words found with tag '{target_tag}'.")
        return

    most_common = tag_counter.most_common(20)
    labels, counts = zip(*most_common)

    matplotlib.pyplot.figure(figsize=(10, 6))
    matplotlib.pyplot.bar(labels, counts, color='skyblue')
    matplotlib.pyplot.xticks(rotation=45, ha='right', fontproperties=FontProperties(fname=os.path.abspath("crf/MingLiU.ttf")))
    matplotlib.pyplot.title(f"Top Words with Tag '{target_tag}'")
    matplotlib.pyplot.xlabel("Words")
    matplotlib.pyplot.ylabel("Frequency")
    matplotlib.pyplot.tight_layout()
    matplotlib.pyplot.show()

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Tag Frequency Statistics")
window.resize(800, 600)

layout = QVBoxLayout()
text_input = QPlainTextEdit()
text_input.setPlaceholderText("Paste your word/tag text here...")
layout.addWidget(text_input)

h_layout = QHBoxLayout()
tag_input = QLineEdit()
tag_input.setPlaceholderText("Enter a tag (e.g., nr)")
h_layout.addWidget(QLabel("Target Tag:"))
h_layout.addWidget(tag_input)

plot_button = QPushButton("Plot Frequency")
h_layout.addWidget(plot_button)
layout.addLayout(h_layout)
window.setLayout(layout)

plot_button.clicked.connect(plot_frequency)

window.show()
sys.exit(app.exec_())
