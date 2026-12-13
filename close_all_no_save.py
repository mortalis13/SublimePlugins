'''
Closes all tabs without saving
'''
import sublime_plugin

class CloseAllNoSaveCommand(sublime_plugin.WindowCommand):
  def run(self):
    views = self.window.views()
    
    for view in views:
      view.set_scratch(True)
      view.close()
