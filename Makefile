PROJECT=Fly-in
PY=python3
MAP=maps/easy/01_linear_path.txt
export PYGAME_HIDE_SUPPORT_PROMPT = 1

install:
	uv sync
run:
	uv run $(PY) -m $(PROJECT) --map $(MAP)
debug:
	uv run $(PY) -m pdb -m $(PROJECT) --map $(MAP)
clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf .mypy_cache
lint:
	uv run $(PY) -m flake8 $(PROJECT)
	uv run $(PY) -m mypy $(PROJECT) \
		--warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs
lint-strict:
	uv run $(PY) -m flake8 $(PROJECT)
	uv run $(PY) -m mypy $(PROJECT) --strict

.PHONY: install run debug clean lint lint-strict
