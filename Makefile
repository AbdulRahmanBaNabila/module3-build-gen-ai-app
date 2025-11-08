# Makefile
# Windows-friendly make targets using `conda run` to avoid shell activation.

ENV_NAME = module3-build-gen-ai-apps

.PHONY: env update run run-dev test lint clean

env:
	@echo "Creating/Updating conda env from environment.yml..."
	-conda env create -f environment.yml || conda env update -n $(ENV_NAME) -f environment.yml
	@echo "Done."

update:
	@echo "Updating environment from environment.yml..."
	conda env update -n $(ENV_NAME) -f environment.yml

run:
	@echo "Starting Flask app (production-ish)..."
	conda run -n $(ENV_NAME) python -m flask --app app run

run-dev:
	@echo "Starting Flask app with debug..."
	conda run -n $(ENV_NAME) python app.py

test:
	@echo "Running llm_test sanity check..."
	conda run -n $(ENV_NAME) python llm_test.py

lint:
	@echo "Basic lint: python -m pyflakes . (if installed)"
	-conda run -n $(ENV_NAME) pyflakes .

clean:
	@echo "Removing __pycache__ and temporary files..."
	-powershell -Command "Get-ChildItem -Recurse -Include __pycache__ | Remove-Item -Recurse -Force"
