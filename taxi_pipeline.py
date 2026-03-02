import dlt
from dlt.sources.helpers import requests

BASE_URL = "https://us-central1-dlthub-analytics.cloudfunctions.net"

@dlt.resource(name="nyc_taxi_data", write_disposition="append")
def nyc_taxi_data():
    page = 1
    while True:
        params = {"page": page}
        response = requests.get(f"{BASE_URL}/nyc_taxi", params=params)
        response.raise_for_status()
        data = response.json()
        if not data:
            break
        yield data
        page += 1

if __name__ == "__main__":
    # Configuramos el pipeline correctamente sin el decorador @dlt.pipeline
    pipeline = dlt.pipeline(
        pipeline_name="taxi_pipeline",
        destination="duckdb",
        dataset_name="nyc_taxi_data",
    )
    
    info = pipeline.run(nyc_taxi_data())
    print(info)
