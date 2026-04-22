install:
	pip install -r requirements.txt

format:
	ruff format .

lint:
	ruff check .

up:
	docker-compose up --build -d

down:
	docker-compose down

run-local:
	python generator.py