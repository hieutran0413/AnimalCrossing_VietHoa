import json
import os
import re

TAG_REGEX = re.compile(r'\{TAG:[^}]+\}')
COMMON_ENGLISH = set([
    "the", "be", "to", "of", "and", "a", "in", "that", "have", "it", "for",
    "not", "on", "with", "he", "as", "you", "do", "at", "this", "but", "his",
    "by", "from", "they", "we", "say", "her", "she", "or", "an", "will", "my",
    "one", "all", "would", "there", "their", "what", "so", "up", "out", "if",
    "about", "who", "get", "which", "go", "when", "make", "can", "like",
    "time", "just", "him", "know", "take", "people", "into", "year", "your",
    "good", "some", "could", "them", "see", "other", "than", "then", "now", "look",
    "only", "come", "its", "over", "think", "also", "back", "after", "use", "two",
    "how", "our", "work", "first", "well", "way", "even", "new", "want", "because",
    "any", "these", "give", "day", "most", "us"
])

untranslated = []
scanned_entries = 0

for root, _, files in os.walk("translated"):
    for file in files:
        if not file.endswith(".json"):
            continue
        fp = os.path.join(root, file)
        rel_path = os.path.relpath(fp, "translated")
        
        with open(fp, "r", encoding="utf-8") as f:
            data = json.load(f)
            
        entries = data.get("entries", []) if isinstance(data, dict) else []
        for e in entries:
            scanned_entries += 1
            text = e.get("dst", "")
            label = e.get("label", "")
            if not isinstance(text, str):
                continue
                
            clean_text = TAG_REGEX.sub(' ', text).lower()
            # remove punctuation
            clean_text = re.sub(r'[^a-zA-Z\s]', ' ', clean_text)
            words = clean_text.split()
            if not words:
                continue
                
            eng_count = sum(1 for w in words if w in COMMON_ENGLISH)
            # If >= 4 common English words and >= 35% of all latin words are common english
            if len(words) >= 4 and eng_count >= 3 and (eng_count / len(words)) > 0.35:
                untranslated.append((rel_path, label, eng_count, len(words), text))

print(f"Scanned {scanned_entries} entries.")
print(f"Total potential untranslated lines: {len(untranslated)}")
for it in untranslated:
    print(f"{it[0]}::{it[1]} (Eng: {it[2]}/{it[3]} words)")
    print("  Text:", repr(it[4][:120]))
