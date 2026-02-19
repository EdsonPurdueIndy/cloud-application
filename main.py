import csv
from collections import Counter
from google.cloud import storage

def analyze_books(event, context):
    bucket_name = event["bucket"]
    file_name = event["name"]

    print(f"Processing file: {file_name} from bucket: {bucket_name}")

    if not file_name.endswith(".csv"):
        print("Not a CSV file. Skipping.")
        return

    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)
    blob = bucket.blob(file_name)

    # Download raw bytes first
    raw_data = blob.download_as_bytes()

    # Decode safely ignoring bad characters
    content = raw_data.decode("utf-8", errors="ignore")

    reader = csv.DictReader(content.splitlines())

    total_rows = 0
    genre_counts = Counter()

    for row in reader:
        total_rows += 1
        genre = row["genre"].strip()
        genre_counts[genre] += 1

        print(f'ID: {row["id"]} | Title: {row["title"]} | Author: {row["author"]} | Genre: {genre}')

    print("\n===== ANALYSIS RESULTS =====")
    print(f"Total number of books: {total_rows}")

    distinct_genres = list(genre_counts.keys())
    print(f"Distinct genres: {distinct_genres}")

    print("\nHistogram (Genre Counts):")
    for genre, count in genre_counts.items():
        print(f"{genre}: {count}")

    if genre_counts:
        most_common_genre, highest_count = genre_counts.most_common(1)[0]
        print(f"\nMost frequent genre: {most_common_genre} ({highest_count} books)")
