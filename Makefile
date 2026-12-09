EXT_DIR := $(lastword $(sort $(wildcard $(HOME)/.vscode/extensions/arreatsystems.theme-catalina-classic-*)))

.PHONY: package release preview

package:
	@npx --yes @vscode/vsce@4 package

release:
	@npx --yes @vscode/vsce@4 publish

preview:
	@test -n "$(EXT_DIR)" || { echo "Extension is not installed. Run: code --extensionDevelopmentPath=$(CURDIR)"; exit 1; }
	@cp -Rf ./icon-theme ./theme ./package.json "$(EXT_DIR)/"
	@echo "Copied to $(EXT_DIR). Reload the VS Code window."
