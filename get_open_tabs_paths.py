"""
Collects all file paths of the current open tabs and writes the result to the current view
"""
import sublime_plugin

class GetOpenTabsPathsCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    view = self.view
    views = view.window().views()
    
    res = ''
    for v in views:
      file_path = v.file_name()
      if file_path:
        res += file_path + '\n'
      
    result_view = view.window().new_file()
    result_view.run_command('insert', {"characters": res})
