'''
Fixes encoding of the selected text
'''
import sublime, sublime_plugin

class FixEncodingCommand(sublime_plugin.TextCommand):
  def fixer(self, text):
    return text.encode('cp1252').decode('cp1251').encode('utf8').decode('utf8')
  
  def run(self, edit):
    view = self.view
    r = sublime.Region(0, view.size())

    sel = view.sel()
    sel.add(r)
    
    text = view.substr(r)
    res = self.fixer(text)
    view.replace(edit, r, res)
    sublime.set_clipboard(res)
    
    sel.clear()
    sel.add(0)
