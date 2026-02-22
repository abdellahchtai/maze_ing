
.PHONY: install run debug clean lint package

install:
	pip install -r requirement.txt


run:
	python3 a_maze_ing.py config.txt

debug: install
	python3 -m pdb a_maze_ing.py config.txt

clean:
	@rm -rf __pycache__/ .mypy_cache/ dist/ *.lock mazegen/__pycache__/

lint: install
	@flake8 . && \
	mypy . --warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs

package: install
	pip3 install --upgrade build
	python3 -m build
