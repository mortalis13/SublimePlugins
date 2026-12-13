"""
Converts selected Python comments to a docstring block
"""
import sublime_plugin

class ConvertDocstringCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    view = self.view
    sel = view.sel()[0]
    
    region = sel
    if sel.a == sel.b:
      region = view.full_line(sel)

    text = view.substr(region)
    text = text.replace('# ', '')
    
    result = f'"""\n{text.rstrip()}\n"""\n'
    view.replace(edit, region, result)
