"""
Copies current line without the newline character
"""
import sublime, sublime_plugin

class CopyLineNofeedCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    view = self.view

    sel = view.sel()
    line = view.line(sel[0])
    line_contents = view.substr(line)
    
    sublime.set_clipboard(line_contents)
