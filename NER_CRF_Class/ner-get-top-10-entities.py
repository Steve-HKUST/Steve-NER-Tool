from collections import Counter

def extract_entities_from_result_txt():
    with open("result.txt", encoding="utf-8") as f:
        lines = f.readlines()

    ns, nr = [], []

    for line in lines:
        line = line.strip()
        if not line:
            continue

        tokens = line.split()
        entity = []
        etype = None

        for token_tag in tokens:
            if '/' not in token_tag:
                continue
            token, tag = token_tag.rsplit('/', 1)

            if '-' in tag:
                prefix, label = tag.split('-', 1)
            else:
                prefix, label = tag, None

            if prefix == 'B':
                if entity and etype in ['ns', 'nr']:
                    (ns if etype == 'ns' else nr).append(''.join(entity))
                entity = [token]
                etype = label
            elif prefix == 'I' and label == etype:
                entity.append(token)
            elif prefix == 'E' and label == etype:
                entity.append(token)
                if etype == 'ns':
                    ns.append(''.join(entity))
                elif etype == 'nr':
                    nr.append(''.join(entity))
                entity = []
                etype = None
            elif prefix == 'S':
                if label == 'ns':
                    ns.append(token)
                elif label == 'nr':
                    nr.append(token)
                entity = []
                etype = None
            else:
                if entity and etype in ['ns', 'nr']:
                    (ns if etype == 'ns' else nr).append(''.join(entity))
                entity = []
                etype = None

        # If there's leftover entity at the end of line
        if entity and etype in ['ns', 'nr']:
            (ns if etype == 'ns' else nr).append(''.join(entity))

    # Show top 10 results
    print("Top 10 ns (locations):")
    for word, count in Counter(ns).most_common(10):
        print(f"{word}: {count}")

    print("\nTop 10 nr (persons):")
    for word, count in Counter(nr).most_common(10):
        print(f"{word}: {count}")

if __name__ == "__main__":
    extract_entities_from_result_txt()
