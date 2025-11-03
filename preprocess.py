import json
import pandas as pd

def extract_relations(json_path):
    with open(json_path, 'r') as f:
        data = json.load(f)

    rows = []

    for doc in data["documents"]:
        doc_id = doc["id"]
        identifier_map = {}  # maps identifier -> list of annotations
        full_text = ""

        for passage in doc["passages"]:
            passage_text = passage.get("text", "")
            full_text += " " + passage_text

            for ann in passage.get("annotations", []):
                identifier_field = ann["infons"]["identifier"]
                entity_type = ann["infons"]["type"]
                text = ann["text"]
                ann_id = ann["id"]
                location = ann["locations"][0]
                offset = location["offset"]
                length = location["length"]

                # Handle multiple identifiers per annotation
                identifiers = [i.strip() for i in identifier_field.split(",")]

                for identifier in identifiers:
                    if identifier not in identifier_map:
                        identifier_map[identifier] = []
                    identifier_map[identifier].append({
                        "text": text,
                        "type": entity_type,
                        "ann_id": ann_id,
                        "offset": offset,
                        "length": length
                    })

        for rel in doc.get("relations", []):
            infons = rel["infons"]
            ent1_id = infons["entity1"]
            ent2_id = infons["entity2"]
            rel_type = infons["type"]
            is_novel = infons.get("novel", "Unknown")

            ent1_info = identifier_map.get(ent1_id, [{"text": "UNKNOWN", "type": "UNKNOWN", "ann_id": "NA", "offset": -1, "length": -1}])[0]
            ent2_info = identifier_map.get(ent2_id, [{"text": "UNKNOWN", "type": "UNKNOWN", "ann_id": "NA", "offset": -1, "length": -1}])[0]

            rows.append({
                "doc_id": doc_id,
                "passage_text": full_text.strip(),

                "entity1_id": ent1_id,
                "entity1_text": ent1_info["text"],
                "entity1_type": ent1_info["type"],
                "entity1_ann_id": ent1_info["ann_id"],
                "entity1_offset": ent1_info["offset"],
                "entity1_length": ent1_info["length"],

                "entity2_id": ent2_id,
                "entity2_text": ent2_info["text"],
                "entity2_type": ent2_info["type"],
                "entity2_ann_id": ent2_info["ann_id"],
                "entity2_offset": ent2_info["offset"],
                "entity2_length": ent2_info["length"],

                "relation_type": rel_type,
                "is_novel": is_novel
            })

    return pd.DataFrame(rows)

if __name__ == "__main__":
    # df = extract_relations("biored_data/Train.BioC.JSON")
    df = extract_relations("biored_data/Test.BioC.JSON")
    print(df.head())
    # df.to_csv("train_preprocessed.csv", index=False)
    df.to_csv("test_preprocessed.csv", index=False)
