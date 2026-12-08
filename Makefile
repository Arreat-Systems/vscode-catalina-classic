release:
	@yarn vsce publish
	@echo "Open https://marketplace.visualstudio.com/manage/publishers/kem-a to Upload."
preview:
	@cp -Rf ./icon-theme ~/.vscode/extensions/kem-a.theme-catalina-classic-*/
	@cp -Rf ./theme ~/.vscode/extensions/kem-a.theme-catalina-classic-*/
	@cp -Rf ./package.json ~/.vscode/extensions/kem-a.theme-catalina-classic-*/
	@echo "Install done, go to VS Code and reload window."