.PHONY: install score generate test clean

install:
	pip install -e .
	pip install -r requirements.txt

score:
	python scripts/score.py

generate:
	python scripts/generate.py

test:
	pytest -q

clean:
	rm -rf __pycache__ src/contentai/__pycache__ .pytest_cache
