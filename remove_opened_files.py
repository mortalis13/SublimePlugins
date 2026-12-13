'''
Removes files linked to the opened tabs
'''
import sublime_plugin
import os

class RemoveOpenedFilesCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    view = self.view
    window = view.window()
    
    views = window.views()
    fpaths = []
    for v in views:
      filepath = v.file_name()
      fpaths.append(filepath)
    
    window.run_command('close_all')
    
    for fp in fpaths:
      print('Removing: ' + str(fp))
      os.remove(fp)
    