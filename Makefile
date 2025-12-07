.PHONY: install run generate train serve test docker

install:
	python3 -m pip install --upgrade pip
	pip3 install -r requirements.txt

generate:
	python3 scripts/generate_synthetic.py --out data/sales.csv

train:
	python3 -m src.models.train --data-path data/sales.csv --model-out models/sales_model.joblib

serve:
	uvicorn src.api.app:app --host 0.0.0.0 --port 8000 --reload

test:
	pytest -q

docker:
	docker build -t sales-forecast:latest .

