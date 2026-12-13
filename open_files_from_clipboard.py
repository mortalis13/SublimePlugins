'''
Opens files from the clipboard
'''
import sublime, sublime_plugin
import os

class OpenFilesFromClipboardCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    text = sublime.get_clipboard()
    lines = text.split()
    for line in lines:
      if os.path.exists(line):
        self.view.window().open_file(line)
    