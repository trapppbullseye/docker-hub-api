run:
	python3 docker_hub_api.py

test:
	python3 tests/test_smoke.py

lint:
	python3 -m py_compile docker_hub_api.py

.PHONY: run test lint
