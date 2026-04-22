# Clickstream E-commerce Data Pipeline

Generator danych w czasie rzeczywistym symulujący ruch użytkowników w sklepie internetowym, zintegrowany z AWS S3.

## Architektura
System generuje zdarzenia takie jak `page_view`, `add_to_cart` oraz `purchase`. Dane są automatycznie partycjonowane w formacie JSON na S3 (`raw_data/year=YYYY/month=MM/day=DD/`), co optymalizuje późniejszą analitykę w narzędziach takich jak AWS Athena czy Snowflake.

## Technologie
* **Python 3.12** (boto3, faker, python-dotenv)
* **Docker** (konteneryzacja generatora)
* **AWS S3** (składowanie danych)
* **Ruff** (linting i szybkie formatowanie kodu)

## Szybki start
1. Skonfiguruj plik `.env` z dostępem do AWS:
   ```text
   AWS_ACCESS_KEY_ID=twoj_klucz
   AWS_SECRET_ACCESS_KEY=twoj_sekret
   AWS_REGION=eu-central-1
