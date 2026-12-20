import ast, json, operator, os
from datetime import datetime
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.utils import platform
from kivymd.app import MDApp
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton

if platform not in ("android", "ios"):
    Window.size = (390, 780)

KV = """
MDScreen:
    md_bg_color: app.bg
    MDBoxLayout:
        orientation: "vertical"
        padding: "18dp"
        spacing: "14dp"
        MDBoxLayout:
            size_hint_y: None
            height: "48dp"
            MDBoxLayout:
                orientation: "vertical"
                MDLabel:
                    text: "MY CALCULATOR"
                    font_style: "Subtitle1"
                    bold: True
                    theme_text_color: "Custom"
                    text_color: app.ink
                MDLabel:
                    text: "Simplemente calcula."
                    font_style: "Caption"
                    theme_text_color: "Custom"
                    text_color: app.muted
            MDIconButton:
                icon: "history"
                theme_icon_color: "Custom"
                icon_color: app.purple
                on_release: app.show_history()
        MDBoxLayout:
            orientation: "vertical"
            size_hint_y: None
            height: "190dp"
            padding: "18dp"
            spacing: "8dp"
            md_bg_color: app.white
            MDLabel:
                text: "RESULTADO"
                font_style: "Caption"
                bold: True
                theme_text_color: "Custom"
                text_color: app.muted
                size_hint_y: None
                height: "22dp"
            MDLabel:
                id: expression
                text: app.expression
                halign: "right"
                valign: "middle"
                font_size: "21sp"
                theme_text_color: "Custom"
                text_color: app.muted
                text_size: self.width, None
            MDLabel:
                id: result
                text: app.result_text
                halign: "right"
                valign: "middle"
                font_size: "43sp"
                bold: True
                theme_text_color: "Custom"
                text_color: app.ink
                text_size: self.width, None
        MDGridLayout:
            cols: 4
            spacing: "10dp"
            row_default_height: "69dp"
            row_force_default: True
            CalcButton:
                text: "AC"
                kind: "utility"
                on_release: app.clear_all()
            CalcButton:
                text: "⌫"
                kind: "utility"
                on_release: app.backspace()
            CalcButton:
                text: "%"
                kind: "utility"
                on_release: app.add_symbol("%")
            CalcButton:
                text: "÷"
                kind: "operator"
                on_release: app.add_symbol("/")
            CalcButton:
                text: "7"
                on_release: app.add_symbol("7")
            CalcButton:
                text: "8"
                on_release: app.add_symbol("8")
            CalcButton:
                text: "9"
                on_release: app.add_symbol("9")
            CalcButton:
                text: "×"
                kind: "operator"
                on_release: app.add_symbol("*")
            CalcButton:
                text: "4"
                on_release: app.add_symbol("4")
            CalcButton:
                text: "5"
                on_release: app.add_symbol("5")
            CalcButton:
                text: "6"
                on_release: app.add_symbol("6")
            CalcButton:
                text: "−"
                kind: "operator"
                on_release: app.add_symbol("-")
            CalcButton:
                text: "1"
                on_release: app.add_symbol("1")
            CalcButton:
                text: "2"
                on_release: app.add_symbol("2")
            CalcButton:
                text: "3"
                on_release: app.add_symbol("3")
            CalcButton:
                text: "+"
                kind: "operator"
                on_release: app.add_symbol("+")
            CalcButton:
                text: "±"
                kind: "utility"
                on_release: app.toggle_sign()
            CalcButton:
                text: "0"
                on_release: app.add_symbol("0")
            CalcButton:
                text: "."
                on_release: app.add_symbol(".")
            CalcButton:
                text: "="
                kind: "equals"
                on_release: app.calculate()
        MDBoxLayout:
            size_hint_y: None
            height: "42dp"
            MDLabel:
                text: "Tus cálculos, siempre a mano"
                font_style: "Caption"
                theme_text_color: "Custom"
                text_color: app.muted
            MDFlatButton:
                text: "HISTORIAL"
                theme_text_color: "Custom"
                text_color: app.purple
                on_release: app.show_history()

<CalcButton@MDRectangleFlatButton>:
    kind: "number"
    font_size: "22sp"
    bold: True
    size_hint: (1, 1)
    radius: [20, 20, 20, 20]
    md_bg_color: app.number_bg if self.kind == "number" else (app.purple if self.kind in ("operator", "equals") else app.utility_bg)
    line_color: self.md_bg_color
    theme_text_color: "Custom"
    text_color: (1, 1, 1, 1) if self.kind in ("operator", "equals") else app.ink
"""

class SafeMath(ast.NodeVisitor):
    OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
           ast.Div: operator.truediv, ast.Pow: operator.pow, ast.Mod: operator.mod,
           ast.USub: operator.neg, ast.UAdd: operator.pos}
    def visit_Expression(self, n): return self.visit(n.body)
    def visit_Constant(self, n):
        if isinstance(n.value, (int, float)): return n.value
        raise ValueError()
    def visit_BinOp(self, n):
        fn = self.OPS.get(type(n.op))
        if fn is None: raise ValueError()
        a, b = self.visit(n.left), self.visit(n.right)
        if isinstance(n.op, ast.Pow) and abs(b) > 10: raise ValueError()
        return fn(a, b)
    def visit_UnaryOp(self, n):
        fn = self.OPS.get(type(n.op))
        if fn is None: raise ValueError()
        return fn(self.visit(n.operand))
    def generic_visit(self, n): raise ValueError()

class Calculator(MDApp):
    expression = ""
    result_text = "0"
    bg = (0.96, 0.95, 0.93, 1)
    white = (1, 1, 1, 1)
    number_bg = (0.91, 0.90, 0.88, 1)
    utility_bg = (0.85, 0.83, 0.90, 1)
    purple = (0.39, 0.29, 0.67, 1)
    ink = (0.16, 0.15, 0.20, 1)
    muted = (0.52, 0.50, 0.57, 1)

    def build(self):
        self.title = "My Calculator"
        self.theme_cls.theme_style = "Light"
        self.theme_cls.primary_palette = "DeepPurple"
        self.history_file = os.path.join(os.path.dirname(__file__), "historial.json")
        try:
            with open(self.history_file, encoding="utf-8") as f: self.history = json.load(f)
        except (OSError, ValueError): self.history = []
        return Builder.load_string(KV)

    def refresh(self):
        self.root.ids.expression.text = self.expression
        self.root.ids.result.text = self.result_text

    def add_symbol(self, s):
        if self.result_text != "0" and not self.expression and s not in "+-*/":
            self.expression = self.result_text
        if s == "%":
            if self.expression: self.expression += "/100"
        elif s == ".":
            current = self.expression.replace("+"," ").replace("-"," ").replace("*"," ").replace("/"," ").split()
            if not current or "." not in current[-1]: self.expression += "."
        else: self.expression += s
        self.result_text = "0"
        self.refresh()

    def clear_all(self):
        self.expression, self.result_text = "", "0"
        self.refresh()

    def backspace(self):
        self.expression = self.expression[:-1]
        self.refresh()

    def toggle_sign(self):
        if self.expression: self.expression = "-(" + self.expression + ")"
        elif self.result_text != "0":
            try: self.result_text = str(-float(self.result_text))
            except ValueError: pass
        self.refresh()

    def calculate(self):
        if not self.expression: return
        try:
            value = SafeMath().visit(ast.parse(self.expression, mode="eval"))
            if isinstance(value, float) and value.is_integer(): value = int(value)
            answer = str(value)
            self.history.insert(0, {"expression": self.expression.replace("*","×").replace("/","÷"),
                                    "result": answer, "date": datetime.now().strftime("%d/%m/%Y %H:%M")})
            self.history = self.history[:100]
            with open(self.history_file, "w", encoding="utf-8") as f:
                json.dump(self.history, f, ensure_ascii=False, indent=2)
            self.result_text = answer
            self.expression = self.expression.replace("*","×").replace("/","÷") + " ="
        except ZeroDivisionError: self.result_text = "No se puede dividir por 0"
        except Exception: self.result_text = "Expresión inválida"
        self.refresh()

    def show_history(self):
        msg = "\\n\\n".join(f"{x.get('expression','')} = {x.get('result','')}\\n{x.get('date','')}" for x in self.history[:12])
        if not msg: msg = "Todavía no tienes operaciones guardadas."
        self.dialog = MDDialog(title="Historial de operaciones", text=msg,
            buttons=[MDFlatButton(text="BORRAR", on_release=self.clear_history),
                     MDFlatButton(text="CERRAR", on_release=lambda *_: self.dialog.dismiss())])
        self.dialog.open()

    def clear_history(self, *_):
        self.history = []
        with open(self.history_file, "w", encoding="utf-8") as f: json.dump([], f)
        self.dialog.dismiss()
        self.dialog = MDDialog(title="Historial eliminado", text="Se borraron todas las operaciones.",
            buttons=[MDFlatButton(text="OK", on_release=lambda *_: self.dialog.dismiss())])
        self.dialog.open()

if __name__ == "__main__":
    Calculator().run()
