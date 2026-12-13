"""
Toggles vim-like input mode
"""
import sublime, sublime_plugin

class ToggleCommandModeCommand(sublime_plugin.TextCommand):
  def run(self, edit):
    settings = sublime.load_settings("Preferences.sublime-settings")
    custom_command_mode = settings.get('custom_command_mode')
    
    if not custom_command_mode is None:
      print('custom_command_mode: ' + str(custom_command_mode))

      settings.set('custom_command_mode', not custom_command_mode)
      sublime.save_settings("Preferences.sublime-settings")

      status = 'OFF' if custom_command_mode is True else 'ON'
      sublime.status_message('[' + status + ']' + ' custom_command_mode ')
