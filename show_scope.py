"""
Shows the scope of the selected text that corresponds to the Sublime Text schema definitions
"""
import sublime_plugin

class ShowScopeCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    view = self.view
    scope_name = view.scope_name(view.sel()[0].b)
    print(scope_name)
    