# Define input and output file paths
input_path = "data/train.txt"
output_path = "data/train-compact.txt"

# Initialize containers
sentences = []              # To store all converted sentences
current_sentence = []       # To build the current sentence

# Read the original line-by-line formatted file
with open(input_path, "r", encoding="utf-8") as infile:
    for line in infile:
        line = line.strip()
        if line == "":
            # Blank line indicates end of a sentence
            if current_sentence:
                # Join tokens into one sentence and save
                sentences.append(" ".join(current_sentence))
                current_sentence = []
        else:
            # Split line into word and POS tag using tab
            if '\t' in line:
                word, tag = line.split("\t")
                current_sentence.append(f"{word}/{tag}")
            else:
                # Warn if line format is invalid
                print(f"Warning: Line ignored due to incorrect format: {line}")

# Append the last sentence if file doesn't end with a blank line
if current_sentence:
    sentences.append(" ".join(current_sentence))

# Write the compact sentence format to the output file
with open(output_path, "w", encoding="utf-8") as outfile:
    for sentence in sentences:
        outfile.write(sentence + "\n")

print("Conversion complete. Output saved to:", output_path)
