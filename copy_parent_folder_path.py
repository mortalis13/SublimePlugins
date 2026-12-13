'''
Copies current file folder path
'''
import sublime, sublime_plugin
import os

class CopyParentFolderPathCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    view = self.view
    file_path = view.file_name()
    folder_path = os.path.dirname(file_path)
    sublime.set_clipboard(folder_path)
    