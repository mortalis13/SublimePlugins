'''
Replaces \ with / in file paths
'''
import sublime, sublime_plugin

class InvertPathSeparatorCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    view = self.view
    r = sublime.Region(0, view.size())

    sel = view.sel()
    sel.add(r)
    
    text = view.substr(r)
    res = text.replace('\\', '/')
    view.replace(edit, r, res)
    sublime.set_clipboard(res)
