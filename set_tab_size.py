"""
Sets tab indent size
"""
import sublime_plugin

class SetTabSizeCommand(sublime_plugin.TextCommand):
  def run(self, edit, size):
    self.view.settings().set('tab_size', size)
