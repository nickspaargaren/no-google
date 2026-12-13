info: 
	@echo "\n=== Available commands ===\n"
	@egrep '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) |  awk 'BEGIN {FS = ":.*?## "}; {printf "\033[33m%-15s\033[0m %s\n", $$1, $$2}'

init: ## Initialize the project
	@uv sync --locked

whois: ## Check all domains with whois
	@cd scripts && uv run --locked python domain-check-api.py

dnscheck: ## Check all domains if they have a response
	@cd scripts && uv run --locked python dnscheck.py

codestyle-check: ## Check all Python scripts code style
	@uv run --locked black . --check

codestyle-fix: ## Fix all Python scripts code style
	@uv run --locked black .
