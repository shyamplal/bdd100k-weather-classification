import json
import os
import urllib.request
from pathlib import Path

root = Path(os.environ["VSC_DATA"]) / "driving_scene_project"
data_dir = root / "data" / "bdd100k"
image_dir = data_dir / "images"
image_dir.mkdir(parents=True, exist_ok=True)

metadata_file = data_dir / "samples.json"
if not metadata_file.exists():
    import urllib.request
    print("Downloading dataset metadata...")
    urllib.request.urlretrieve(
        "https://huggingface.co/datasets/dgural/bdd100k/resolve/main/samples.json",
        metadata_file
    )

with open(metadata_file) as f:
    data = json.load(f)

samples = data["samples"] if isinstance(data, dict) else data

classes = {"clear", "overcast", "snowy", "rainy", "partly cloudy"}

selected = [
    s for s in samples
    if (s.get("weather") or {}).get("label") in classes
]

print(f"Selected images: {len(selected)}")

base_url = "https://huggingface.co/datasets/dgural/bdd100k/resolve/main/"

for i, sample in enumerate(selected, 1):
    relative_path = sample["filepath"]
    filename = Path(relative_path).name
    destination = image_dir / filename

    if destination.exists() and destination.stat().st_size > 0:
        continue

    url = base_url + relative_path

    try:
        urllib.request.urlretrieve(url, destination)
    except Exception as e:
        destination.unlink(missing_ok=True)
        print(f"Failed: {filename} - {e}")

    if i % 100 == 0:
        print(f"Processed {i}/{len(selected)}")

print("Download process finished.")
