"""
Combines multiple lines from the clipboard with commas, and writes the resulting line to the current view
Args:
  wrap_quotes: wraps each combined line with quotes
  new_line: preserves line breaks between the lines
"""
import sublime, sublime_plugin

class PasteWithCommasCommand(sublime_plugin.TextCommand):
  def run(self, edit, wrap_quotes=True, new_line=False):
    view = self.view
    
    text = sublime.get_clipboard()
    lines = text.split('\n')
    
    res = ''
    
    for i in range(0, len(lines)):
      line = lines[i].strip()
      if not len(line):
        continue
      
      if wrap_quotes:
        line = '\'' + line + '\''
      
      sep = ', '
      if new_line:
        sep = ',\n'
      if i == len(lines) - 1:
        sep = ''
      
      res += line + sep
      
    view.insert(edit, view.sel()[0].a, res)
