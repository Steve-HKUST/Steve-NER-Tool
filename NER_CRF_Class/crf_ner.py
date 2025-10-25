import sys
import os
import subprocess
from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton, QLabel, QTextEdit,
    QFileDialog, QVBoxLayout, QMessageBox
)

dataset_path = ""
input_path = ""

def select_dataset():
    global dataset_path
    path, _ = QFileDialog.getOpenFileName(window, "Select Training Dataset", "", "Text Files (*.txt)")
    if path:
        dataset_path = path
        lbl_dataset.setText(f"Dataset: {path}")      

def train_model():
    if not dataset_path or not os.path.exists("crf/template"):
        QMessageBox.warning(window, "Error", "Dataset or template file missing!")
        return

    if sys.platform == "win32":
        crf_learn_exec = "crf/crf_learn.exe"
        env = None
    else:
        crf_learn_exec = "crf/crf_learn"
        env = os.environ.copy()
        env["DYLD_LIBRARY_PATH"] = os.path.abspath("crf")    

    try:
        result = subprocess.run([
            crf_learn_exec,
            "crf/template",
            dataset_path,
            "crf/model.crf"
        ], stderr=subprocess.PIPE, env=env)

        stderr_text = result.stderr.decode('utf-8', errors='ignore')

        if result.returncode == 0:
            QMessageBox.information(window, "Training", "Model trained successfully!")
        else:
            QMessageBox.critical(window, "Training Error", stderr_text)

    except Exception as e:
        QMessageBox.critical(window, "Error", str(e))

def select_input():
    global input_path
    path, _ = QFileDialog.getOpenFileName(window, "Select Raw Input", "", "Text Files (*.txt)")
    if path:
        input_path = path
        lbl_input.setText(f"Input: {path}")

def predict():
    if not input_path:
        QMessageBox.warning(window, "Error", "Please select input file first.")
        return
    if not os.path.exists("crf/model.crf"):
        QMessageBox.warning(window, "Error", "Model file not found. Please train the model first.")
        return

    # Read the entire input text
    with open(input_path, 'r', encoding='utf-8') as fin:
        text = fin.read()

    # Write one character per line, add blank line after '。'
    with open("formatted_input.txt", 'w', encoding='utf-8') as fout:
        for char in text:
            fout.write(char + '\n')
            if char == '。':
                fout.write('\n')


    if sys.platform == "win32":
        crf_test_exec = "crf/crf_test.exe"
        env = None
    else:
        crf_test_exec = "crf/crf_test"
        env = os.environ.copy()
        env["DYLD_LIBRARY_PATH"] = os.path.abspath("crf")

    try:     
        result = subprocess.run([
            crf_test_exec,
            "-m", "crf/model.crf",
            "formatted_input.txt"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)

        stdout_text = result.stdout.decode('utf-8', errors='ignore')
        stderr_text = result.stderr.decode('utf-8', errors='ignore')

        if result.returncode != 0:
            QMessageBox.critical(window, "Prediction Error", stderr_text)
            return

        output_text = stdout_text.replace('\t', '/').replace('\r\n', ' ').replace('\n', ' ').strip()
        output_box.setPlainText(output_text)

    except Exception as e:
        QMessageBox.critical(window, "Error", str(e))


app = QApplication([])

window = QWidget()
window.setWindowTitle("CRF NER GUI")
window.resize(400, 500)

btn_select_dataset = QPushButton("1. Select Training Dataset")
lbl_dataset = QLabel("No dataset selected")
btn_train = QPushButton("2. Train CRF Model")
btn_select_input = QPushButton("3. Select Raw Input")
lbl_input = QLabel("No input selected")
btn_predict = QPushButton("4. Predict NER Tags")
output_box = QTextEdit()

layout = QVBoxLayout()
layout.addWidget(btn_select_dataset)
layout.addWidget(lbl_dataset)
layout.addWidget(btn_train)
layout.addWidget(btn_select_input)
layout.addWidget(lbl_input)
layout.addWidget(btn_predict)
layout.addWidget(QLabel("Prediction Output:"))
layout.addWidget(output_box)
window.setLayout(layout)

btn_select_dataset.clicked.connect(select_dataset)
btn_train.clicked.connect(train_model)
btn_select_input.clicked.connect(select_input)
btn_predict.clicked.connect(predict)

window.show()
sys.exit(app.exec_())
