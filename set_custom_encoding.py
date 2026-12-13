'''
Sets custom encoding for the current view
'''
import sublime_plugin
  
class SetCustomEncodingCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    view = self.view
    view.window().run_command('reopen', {"encoding": "Hexadecimal"})
    enc = view.encoding()
    print(enc)
