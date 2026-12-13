"""
Separates variable declaration from its usage
"""
import sublime, sublime_plugin

from user_modules.general_functions import *

class SeparateVariableCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    view = self.view
    r = view.sel()[0]
    sel_text = view.substr(r)
    
    add_init = ''
    
    var_decl = regex_search(sel_text, r'^\S+ \S+') + add_init + ';'
    var_impl = regex_search(sel_text, r'^\S+ (.+$)', 1)
    
    line_r = view.line(r)
    add_spaces = view.substr(sublime.Region(line_r.a, r.a))
    
    res = var_decl + '\n' + add_spaces + var_impl
    view.replace(edit, r, res)
    
    old_sel = view.sel()[0].b
    view.sel().clear()
    view.sel().add(old_sel)
    