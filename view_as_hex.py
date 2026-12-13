'''
Converts the text from the current view to the corresponding hex codepoints
'''
import sublime, sublime_plugin

class ViewAsHexCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    view = self.view
    window = view.window()
    
    r = sublime.Region(0, view.size())
    text = view.substr(r)
    
    res = ''
    for ch in text:
      hv = hex(ord(ch)).replace('0x', '')
      if len(hv) == 1:
        hv = '0' + hv
      res += hv + ' '
      if hv == '0a':
        res += '\n'
      
    view.replace(edit, r, res)
    