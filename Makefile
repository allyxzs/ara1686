.PHONY: build test demo grafico serve assets check clean
build:
	@true
test:
	PYTHONPATH=src python3 -m unittest discover -s tests -v
demo:
	./bin/ara1686 demo
grafico:
	./bin/ara1686 grafico assets/grafico.svg
serve:
	./bin/ara1686 serve
assets:
	python3 tools/make_assets.py
check: test
	cp assets/grafico.svg .grafico.before
	./bin/ara1686 grafico assets/grafico.svg
	diff .grafico.before assets/grafico.svg
	rm -f .grafico.before
	./bin/ara1686 demo > /dev/null
	./bin/ara1686 calc exemplo/entrada.json > /dev/null
clean:
	rm -rf src/*/__pycache__ tests/__pycache__
