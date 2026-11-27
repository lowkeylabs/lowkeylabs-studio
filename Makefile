.DEFAULT_GOAL := help
.PHONY: help check preview render

help:
	@printf '%s\n' 'make check   - report installed tool versions' 'make preview - start local Quarto preview' 'make render  - render site into docs/ and add .nojekyll'

check:
	quarto --version
	python3 --version
	uv --version

preview:
	quarto preview

render:
	quarto render
	touch docs/.nojekyll
