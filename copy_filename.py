"""
Copies current view file path
"""
import sublime, sublime_plugin
import os
import re

class CopyFilenameCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    filename = os.path.basename(self.view.file_name())
    filename = re.sub(r"\.[^\.]+$","",filename)
    sublime.set_clipboard(filename)
