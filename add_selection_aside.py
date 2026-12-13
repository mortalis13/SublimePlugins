'''
Adds selection cursor 1 position to the right of the current cursor position
'''
import sublime_plugin

class AddSelectionAsideCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    view = self.view
    
    sel = view.sel()
    last_sel = len(sel) - 1
    cur_sel_start = sel[last_sel].a
    
    cur_sel_start += 1
    sel.add(cur_sel_start)
