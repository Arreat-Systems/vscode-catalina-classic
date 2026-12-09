"""Write the syntax colors of both themes from one shared role table.

Usage: python3 tools/build_syntax.py [<repo>] [<out_dir>]
Reads <repo>/theme/*.json (default: this repo), writes <out_dir>/ (default: <repo>/theme/).
Edit the tables here, not the theme files: a run rewrites the syntax rules and the keys in UI.
Palette values come from palette.py (Catalina system colors, 4.5:1 on the editor).
"""
import json, os, sys

PALETTE = {
    "light": {"plain": "#262626", "comment": "#76767B", "keyword": "#A84BD7", "string": "#E91D19",
              "number": "#0072F0", "attribute": "#AE6402", "declaration": "#027FAA", "project": "#028A21",
              "system": "#5856D6", "link": "#0068DA"},
    "dark": {"plain": "#DDDDDD", "comment": "#98989D", "keyword": "#BF5AF2", "string": "#FF453A",
             "number": "#0A84FF", "attribute": "#FF9F0A", "declaration": "#64D2FF", "project": "#32D74B",
             "system": "#7275FE", "link": "#419CFF"},
}

# (name, scopes, role or None, fontStyle or None). fontStyle "" resets bold inherited from a parent rule.
RULES = [
    ("Embedded code", ["meta.embedded", "meta.template.expression"], "plain", ""),
    ("Comment", ["comment", "punctuation.definition.comment"], "comment", None),
    ("Documentation tag", ["comment storage.type", "comment keyword", "comment entity.name.type",
                           "comment variable", "comment punctuation.definition.block.tag"], "comment", ""),
    ("String", ["string", "punctuation.definition.string", "constant.regexp"], "string", None),
    ("Number and character", ["constant.numeric", "constant.character", "constant.other.color",
                              "constant.other.placeholder", "constant.other.symbol", "keyword.other.unit"], "number", ""),
    ("Keyword", ["keyword", "storage.type", "storage.modifier", "constant.language", "variable.language",
                 "keyword.operator.new", "keyword.operator.expression", "keyword.operator.word",
                 "keyword.operator.logical.python"], "keyword", "bold"),
    ("Operator", ["keyword.operator", "storage.type.function.arrow"], "plain", ""),
    ("Interpolation", ["punctuation.definition.template-expression", "punctuation.section.embedded"], "keyword", ""),
    ("Tag", ["entity.name.tag"], "keyword", None),
    ("Attribute, preprocessor, decorator", ["entity.other.attribute-name", "keyword.control.directive",
                                            "punctuation.definition.directive", "entity.name.function.preprocessor",
                                            "entity.name.function.macro", "entity.name.function.decorator",
                                            "punctuation.decorator", "punctuation.definition.decorator",
                                            "storage.type.annotation", "punctuation.definition.annotation"], "attribute", ""),
    ("Declaration", ["entity.name.type.class", "entity.name.type.interface", "entity.name.type.enum",
                     "entity.name.type.struct", "entity.name.type.alias", "entity.name.type.module"], "declaration", None),
    ("Project name", ["entity.name.function", "entity.name.type", "entity.name.namespace", "entity.other.inherited-class",
                      "variable.other.constant.property", "variable.other.enummember", "variable.other.property",
                      "variable.other.object.property", "support.type.property-name.json", "entity.name.tag.yaml"],
     "project", None),
    ("Library name", ["support"], "system", None),
    ("Link", ["markup.underline.link", "string.other.link"], "link", "underline"),
    ("Markup bold", ["markup.heading", "markup.bold"], None, "bold"),
    ("Markup italic", ["markup.italic"], None, "italic"),
    ("Markup code", ["markup.inline.raw", "markup.fenced_code", "markup.raw"], "comment", None),
    ("Log info", ["token.info-token"], "declaration", None),
    ("Log warning", ["token.warn-token"], "attribute", None),
    ("Log error", ["token.error-token"], "string", None),
    ("Log debug", ["token.debug-token"], "keyword", None),
]

SEMANTIC = {
    "project": ["namespace", "class", "interface", "enum", "struct", "type", "typeParameter", "function", "method",
                "property", "enumMember", "variable.readonly"],
    "declaration": ["namespace.declaration", "class.declaration", "interface.declaration", "enum.declaration",
                    "struct.declaration", "type.declaration", "typeParameter.declaration", "function.declaration",
                    "method.declaration", "property.declaration"],
    "system": ["namespace.defaultLibrary", "class.defaultLibrary", "interface.defaultLibrary", "enum.defaultLibrary",
               "struct.defaultLibrary", "type.defaultLibrary", "function.defaultLibrary", "method.defaultLibrary",
               "property.defaultLibrary", "enumMember.defaultLibrary", "variable.defaultLibrary",
               "variable.readonly.defaultLibrary"],
    "attribute": ["macro", "decorator"],
    "plain": ["variable.readonly.local"],
}

# UI keys the generator owns, kept in sync across both themes. None removes a key.
UI = {
    "light": {"editor.foreground": "#262626", "editor.findMatchBackground": "#FFFF00",
              "editor.findMatchForeground": "#000000", "editor.findMatchHighlightBackground": "#FFFF0066",
              "selection.background": "#B3D7FF", "terminal.background": "#F9F9F9",
              "terminal.selectionBackground": "#B3D7FF", "titleBar.inactiveBackground": "#FDFDFD99",
              "button.secondaryForeground": "#242424", "notifications.border": "#D3D3D3",
              "editorIndentGuide.background": None, "editorIndentGuide.background1": "#E3E4E4",
              "editorIndentGuide.activeBackground": None, "editorIndentGuide.activeBackground1": "#D2D2D2",
              "editorBracketHighlight.foreground1": "#917306", "editorBracketHighlight.foreground2": "#EB0145",
              "editorBracketHighlight.foreground3": "#0072F0",
              "editorBracketHighlight.unexpectedBracket.foreground": "#E91D19"},
    "dark": {"editor.foreground": "#DDDDDD", "editor.findMatchBackground": "#FFFF00",
             "editor.findMatchForeground": "#000000", "editor.findMatchHighlightBackground": "#FFFF0033",
             "button.secondaryForeground": "#E1E1E1", "notificationCenterHeader.background": "#333333",
             "notifications.border": "#3C3C3C", "titleBar.inactiveForeground": "#CCCCCC99",
             "editorIndentGuide.background": None, "editorIndentGuide.background1": "#303030",
             "editorIndentGuide.activeBackground1": "#E3E4E229",
             "editorBracketHighlight.foreground1": "#FFD60A", "editorBracketHighlight.foreground2": "#FF375F",
             "editorBracketHighlight.foreground3": "#0A84FF",
             "editorBracketHighlight.unexpectedBracket.foreground": "#FF453A"},
}

FILES = {"light": "catalina-classic.json", "dark": "catalina-classic-dark.json"}


def build(theme, t):
    p = PALETTE[t]
    for k, v in UI[t].items():
        if v is None:
            theme["colors"].pop(k, None)
        else:
            theme["colors"][k] = v
    theme["colors"] = dict(sorted(theme["colors"].items()))
    theme["semanticHighlighting"] = True
    rules = []
    for name, scopes, role, style in RULES:
        s = {}
        if role:
            s["foreground"] = p[role]
        if style is not None:
            s["fontStyle"] = style
        rules.append({"name": name, "scope": scopes, "settings": s})
    theme["tokenColors"] = rules
    theme["semanticTokenColors"] = {sel: p[role] for role, sels in SEMANTIC.items() for sel in sels}
    return theme


def dump(v, ind=0):
    """JSON in the repo's style: 2-space indent, short string arrays on one line (80 columns)."""
    pad, pad2 = "  " * ind, "  " * (ind + 1)
    if isinstance(v, dict):
        if not v:
            return "{}"
        items = [f'{pad2}{json.dumps(k)}: {dump(x, ind + 1)}' for k, x in v.items()]
        return "{\n" + ",\n".join(items) + "\n" + pad + "}"
    if isinstance(v, list):
        if all(isinstance(x, str) for x in v):
            one = "[" + ", ".join(json.dumps(x) for x in v) + "]"
            if len(pad2) + len(one) + 12 <= 80:
                return one
        return "[\n" + ",\n".join(pad2 + dump(x, ind + 1) for x in v) + "\n" + pad + "]"
    return json.dumps(v)


def main():
    repo = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(repo, "theme")
    for t, f in FILES.items():
        theme = json.load(open(os.path.join(repo, "theme", f)))
        order = ["$schema", "name", "maintainers", "type", "semanticClass", "semanticHighlighting", "colors",
                 "tokenColors", "semanticTokenColors"]
        theme = build(theme, t)
        theme = {k: theme[k] for k in order if k in theme}
        with open(os.path.join(out, f), "w") as fh:
            fh.write(dump(theme) + "\n")
        print("wrote", os.path.join(out, f))


if __name__ == "__main__":
    main()
