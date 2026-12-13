'''
Creates empty files from the list contained in the clipboard
'''
import sublime, sublime_plugin
import os
import sys

class CreateFilesFromClipboardCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    view = self.view
    
    current_path = os.path.dirname(view.file_name()) + '/'
    
    text = sublime.get_clipboard()
    lines = text.split()
    for line in lines:
      try:
        fp = current_path + line
        if not os.path.exists(fp):
          hfile = open(fp, 'w')
          hfile.close()
      except:
        msg = "-- Create file Exception:\n{0}\n{1}"
        msg = msg.format(sys.exc_info()[0], sys.exc_info()[1])
        print(msg)
        break
        