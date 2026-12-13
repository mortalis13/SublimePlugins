"""
Creates folders from the current view following to the format:
  destination path
  folder_name_1
  folder_name_2
  ...
"""
import sublime, sublime_plugin
import os

class CreateFoldersFromSelectionCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    folder = '/'
    
    view = self.view
    r = sublime.Region(0, view.size())
    lines = view.lines(r)
    
    folders_count = 0
    first_line = True
    
    for line in lines:
      if first_line:
        folder = view.substr(line).strip()
        first_line = False
      else:
        name = view.substr(line).strip()
        
        if not len(name) == 0:
          full_path = folder + '/' + name
          if not os.path.exists(full_path):
            os.mkdir(full_path)
            folders_count += 1
